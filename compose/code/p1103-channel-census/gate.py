#!/usr/bin/env python3
"""p1103 - licence CHANNEL census over the whole inherited agentic census.

Pays nomination #1 of p1102: 64-L1 showed a single repository can declare two
incompatible licences in two channels, and that the AUTOMATIC channel (the
manifest, read by npm/pip and by every SCA scanner) lied in the PERMISSIVE
direction. This generalises that from n=1 to the full census.

Channels, in the order a reader meets them:
  FILE     - LICENSE / LICENCE / COPYING / UNLICENSE at the repo root
  MANIFEST - package.json "license", pyproject.toml license
  README   - a shields.io licence badge or a '## Licence' section
Each is read from the repository's OWN SERVED BYTES (shallow clone), never
from a badge, an aggregator, or the GitHub licence tab.

Run:  python3 -I gate.py <clones-dir>
"""
import json
import os
import re
import sys
import hashlib

LICENCE_FILENAMES = (
    "LICENSE", "LICENCE", "COPYING", "UNLICENSE",
    "LICENSE.md", "LICENCE.md", "COPYING.md", "LICENSE.txt", "LICENCE.txt",
    "COPYING.txt", "LICENSE-MIT", "LICENSE-APACHE",
)

# Ordered: the FIRST match wins, so the more specific pattern comes first.
TEXT_MARKERS = (
    # p1103: BSL-1.1 is SOURCE-AVAILABLE, NOT open source. It was found in this
    # pass declaring MIT in package.json, which is why it leads the table: a
    # studio's SCA scanner reads the manifest and passes it green.
    ("BUSL-1.1", ("Business Source License 1.1",)),
    ("BUSL-1.1", ("Business Source License",)),
    ("AGPL-3.0", ("GNU AFFERO GENERAL PUBLIC LICENSE",)),
    ("LGPL-3.0", ("GNU LESSER GENERAL PUBLIC LICENSE", "Version 3")),
    ("GPL-3.0", ("GNU GENERAL PUBLIC LICENSE", "Version 3")),
    ("GPL-2.0", ("GNU GENERAL PUBLIC LICENSE", "Version 2")),
    ("LGPL-2.1", ("GNU LESSER GENERAL PUBLIC LICENSE", "Version 2.1")),
    ("GPL-3.0", ("GNU GENERAL PUBLIC LICENSE",)),
    ("Apache-2.0", ("Apache License", "Version 2.0, January 2004")),
    ("CC0-1.0", ("CC0 1.0 Universal",)),
    ("CC-BY-SA-4.0", ("Attribution-ShareAlike 4.0 International",)),
    ("CC-BY-4.0", ("Attribution 4.0 International",)),
    ("Unlicense", ("This is free and unencumbered software released into the public domain",)),
    ("BSD-3-Clause", ("Redistributions in binary form must reproduce",
                      "Neither the name of",)),
    ("BSD-2-Clause", ("Redistributions in binary form must reproduce",)),
    ("ISC", ("Permission to use, copy, modify, and/or distribute this software",)),
    ("MIT", ("Permission is hereby granted, free of charge",)),
)

# Grant strength. Higher = more permissive = more freedom conceded to a studio.
# The POINT of the ranking is to give "direction" an operational meaning:
# a contradiction "points permissive" when the machine-read channel scores
# ABOVE the human-read one.
GRANT_RANK = {
    "CC0-1.0": 4, "Unlicense": 4,
    "MIT": 3, "ISC": 3, "BSD-2-Clause": 3, "BSD-3-Clause": 3, "Apache-2.0": 3,
    "CC-BY-4.0": 2, "LGPL-3.0": 2, "LGPL-2.1": 2, "MPL-2.0": 2,
    "CC-BY-SA-4.0": 1, "GPL-3.0": 1, "GPL-2.0": 1, "AGPL-3.0": 1,
    # Rank 0 = no grant a studio may build a commercial deliverable on.
    # BUSL-1.1 forbids commercial hosting/embedding until its Change Date, so it
    # ranks BELOW every copyleft licence here, which do at least grant use.
    "BUSL-1.1": 0,
    "NONE": 0, "UNKNOWN": 0,
}
# Licences that are source-available but NOT open source. Kept separate from the
# rank because "rank 0" also means "we could not tell", and these two must never
# be reported as the same thing.
NOT_OPEN_SOURCE = ("BUSL-1.1",)
# Channels a machine reads without a human in the loop.
MACHINE_CHANNELS = ("MANIFEST",)
HUMAN_CHANNELS = ("FILE", "README")


def sha12(b):
    return hashlib.sha256(b).hexdigest()[:12]


# C7: a licence text may MENTION another licence. GPL-2.0's closing section
# ("How to Apply These Terms") tells library authors to "use the GNU Lesser
# General Public License instead of this License", so a whole-document substring
# match read OpenEMIS/core's GPL-2.0 as LGPL-3.0 -- i.e. as MORE permissive than
# it is, failing in the dangerous direction for the THIRD time in this pass.
# Fix: identify from the TITLE BLOCK first, where a licence names ITSELF, and
# only fall back to the whole document when the title block settles nothing.
TITLE_BLOCK_CHARS = 400


def identify_text(text):
    head = text[:TITLE_BLOCK_CHARS]
    for scope in (head, text):
        for spdx, markers in TEXT_MARKERS:
            if all(m.lower() in scope.lower() for m in markers):
                return spdx
    return "UNKNOWN"


def normalise_licence_text(text, spdx):
    """64-L2: the RAW byte count does not identify the grant.

    Strips exactly what varies between two copies of the SAME grant:
      - the copyright holder line(s)
      - Apache-2.0's 'How to apply' appendix
      - http/https modernisation
      - whitespace runs and blank lines
    Anything NOT stripped is grant text, so two copies of one grant must
    collapse to one normalised form.
    """
    t = text
    if spdx == "Apache-2.0":
        idx = t.find("APPENDIX: How to apply the Apache License")
        if idx != -1:
            t = t[:idx]
    lines = []
    for ln in t.splitlines():
        s = ln.strip()
        if not s:
            continue
        low = s.lower()
        if low.startswith("copyright") or "all rights reserved" in low:
            continue
        s = s.replace("http://", "https://")
        s = re.sub(r"\s+", " ", s)
        lines.append(s)
    return "\n".join(lines)


def read_file_channel(root):
    for name in LICENCE_FILENAMES:
        p = os.path.join(root, name)
        if os.path.isfile(p):
            raw = open(p, "rb").read()
            text = raw.decode("utf-8", "replace")
            spdx = identify_text(text)
            norm = normalise_licence_text(text, spdx)
            return {
                "present": True, "filename": name, "spdx": spdx,
                "bytes": len(raw), "sha12": sha12(raw),
                "norm_bytes": len(norm.encode()), "norm_sha12": sha12(norm.encode()),
            }
    return {"present": False, "filename": None, "spdx": "NONE",
            "bytes": 0, "sha12": None, "norm_bytes": 0, "norm_sha12": None}


def _spdx_from_token(tok):
    """Map a manifest/badge token onto our SPDX vocabulary, conservatively."""
    if not tok:
        return None
    t = str(tok).strip().strip('"').replace("_", "-")
    t = re.sub(r"\s+", "-", t)
    up = t.upper()
    table = {
        "MIT": "MIT", "ISC": "ISC", "APACHE-2.0": "Apache-2.0",
        "APACHE2.0": "Apache-2.0", "APACHE-2": "Apache-2.0",
        "BSD-3-CLAUSE": "BSD-3-Clause", "BSD-2-CLAUSE": "BSD-2-Clause",
        "GPL-3.0": "GPL-3.0", "GPL-3.0-ONLY": "GPL-3.0", "GPLV3": "GPL-3.0",
        "AGPL-3.0": "AGPL-3.0", "AGPL-3.0-ONLY": "AGPL-3.0",
        "LGPL-3.0": "LGPL-3.0", "MPL-2.0": "MPL-2.0",
        "CC0-1.0": "CC0-1.0", "UNLICENSE": "Unlicense",
        "CC-BY-4.0": "CC-BY-4.0", "CC-BY-SA-4.0": "CC-BY-SA-4.0",
    }
    if up in table:
        return table[up]
    if up.startswith("CC-BY-SA"):
        return "CC-BY-SA-4.0"
    if up.startswith("CC-BY"):
        return "CC-BY-4.0"
    return "UNKNOWN"


def read_manifest_channel(root):
    out = []
    pj = os.path.join(root, "package.json")
    if os.path.isfile(pj):
        try:
            d = json.load(open(pj, encoding="utf-8", errors="replace"))
            lic = d.get("license") or d.get("licence")
            if isinstance(lic, dict):
                lic = lic.get("type")
            out.append({"file": "package.json", "declared": lic,
                        "spdx": _spdx_from_token(lic) if lic else "NONE"})
        except Exception as e:
            out.append({"file": "package.json", "declared": None,
                        "spdx": "UNKNOWN", "error": type(e).__name__})
    pt = os.path.join(root, "pyproject.toml")
    if os.path.isfile(pt):
        txt = open(pt, encoding="utf-8", errors="replace").read()
        m = re.search(r'(?m)^\s*license\s*=\s*(.+)$', txt)
        declared = None
        if m:
            v = m.group(1).strip()
            mm = re.search(r'text\s*=\s*"([^"]+)"', v)
            if mm:
                declared = mm.group(1)
            else:
                mm = re.match(r'"([^"]+)"', v)
                if mm and not mm.group(1).upper().endswith(("LICENSE", "LICENCE")):
                    declared = mm.group(1)
        if declared is None:
            mc = re.search(r'(?m)^\s*classifiers\s*=', txt)
            if mc:
                mm = re.search(r'License :: OSI Approved :: ([^"\']+)', txt)
                if mm:
                    declared = mm.group(1).strip()
        out.append({"file": "pyproject.toml", "declared": declared,
                    "spdx": _spdx_from_token(declared) if declared else "NONE"})
    return out


def read_readme_channel(root):
    for name in ("README.md", "readme.md", "README.MD", "README.rst", "README"):
        p = os.path.join(root, name)
        if not os.path.isfile(p):
            continue
        txt = open(p, encoding="utf-8", errors="replace").read()
        claims = []
        for m in re.finditer(r'(?:license|licence)-([A-Za-z0-9.\-+_%]+?)-(?:blue|green|brightgreen|yellow|orange|red|lightgrey|informational)', txt, re.I):
            claims.append(m.group(1).replace("%20", "-"))
        m = re.search(r'(?mi)^#{1,6}\s*(?:\d+\.?\s*)?(?:license|licence|licensing)\b(.{0,400})', txt, re.S)
        section = m.group(1) if m else ""
        for pat, spdx in (
            (r'\bAGPL[- ]?3', "AGPL-3.0"), (r'\bLGPL[- ]?3', "LGPL-3.0"),
            (r'\bGPL[- ]?3|GPLv3', "GPL-3.0"),
            (r'Apache[ -]?(?:License[, ]*)?(?:Version )?2', "Apache-2.0"),
            (r'CC[ -]?BY[ -]?SA', "CC-BY-SA-4.0"), (r'CC[ -]?BY(?![ -]?SA)', "CC-BY-4.0"),
            (r'\bCC0\b', "CC0-1.0"), (r'\bUnlicense\b', "Unlicense"),
            (r'\bBSD[ -]?3', "BSD-3-Clause"), (r'\bISC\b', "ISC"), (r'\bMIT\b', "MIT"),
        ):
            if re.search(pat, section, re.I):
                claims.append(spdx)
                break
        norm = []
        for c in claims:
            s = _spdx_from_token(c)
            if s and s != "UNKNOWN":
                norm.append(s)
            elif c.upper() in ("CUSTOM", "PROPRIETARY"):
                norm.append("UNKNOWN")
        seen, ded = set(), []
        for c in norm:
            if c not in seen:
                seen.add(c)
                ded.append(c)
        return {"file": name, "claims": ded}
    return {"file": None, "claims": []}


def audit(root):
    f = read_file_channel(root)
    man = read_manifest_channel(root)
    rd = read_readme_channel(root)

    channel_values = {}
    if f["present"]:
        channel_values["FILE"] = {f["spdx"]}
    man_spdx = {m["spdx"] for m in man if m["spdx"] not in (None, "NONE")}
    if man_spdx:
        channel_values["MANIFEST"] = man_spdx
    if rd["claims"]:
        channel_values["README"] = set(rd["claims"])

    distinct = set()
    for vals in channel_values.values():
        distinct |= vals
    contradiction = len(distinct) > 1

    direction = None
    if contradiction:
        mach = [GRANT_RANK.get(v, 0) for ch in MACHINE_CHANNELS
                for v in channel_values.get(ch, ())]
        hum = [GRANT_RANK.get(v, 0) for ch in HUMAN_CHANNELS
               for v in channel_values.get(ch, ())]
        if mach and hum:
            direction = ("PERMISSIVE" if max(mach) > max(hum)
                         else "RESTRICTIVE" if max(mach) < max(hum) else "LEVEL")
        else:
            direction = "SINGLE-SIDED"

    return {
        "file_channel": f,
        "manifest_channel": man,
        "readme_channel": rd,
        "channels_present": sorted(channel_values),
        "distinct_licences": sorted(distinct),
        "contradiction": contradiction,
        "direction": direction,
        "has_manifest": bool(man),
        "no_file_but_declared": (not f["present"]) and bool(man_spdx or rd["claims"]),
    }


def main(clones_dir):
    rows = {}
    for d in sorted(os.listdir(clones_dir)):
        root = os.path.join(clones_dir, d)
        if not os.path.isdir(root):
            continue
        rows[d.replace("__", "/")] = audit(root)
    print(json.dumps(rows, indent=1, sort_keys=True, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/p1103clones")
