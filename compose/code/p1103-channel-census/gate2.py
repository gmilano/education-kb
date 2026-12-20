#!/usr/bin/env python3
"""p1103 gate, CORRECTED pass — the four false-positive causes that `gate.py` hit.

`gate.py` flagged 7 of 20 repositories as declaring contradictory licences.
Hand reading of all 7 found FOUR were defects of the instrument, not of the
world, and — this is the finding — all four landed on repositories that were
being MORE precise than average, not less. The corrections:

  C1 SHIELDS-ESCAPE   a shields.io badge writes a literal '-' as '--', so
                      'License-CC%20BY--SA%204.0' is CC BY-SA 4.0, not CC BY 4.0.
  C2 SPDX-SUFFIX      'AGPL-3.0-or-later' / '-only' are exact SPDX ids, not
                      unknown tokens.
  C3 SCOPED-CLAIM     'Code: MIT. Data: CC BY-SA 4.0' states TWO licences over
                      TWO assets. Only the unscoped/code-scoped claim is the
                      repository's code licence.
  C4 MANIFEST-POINTER pyproject's `license = { file = "LICENSE" }` is a POINTER
                      to the file channel, not an independent value; a
                      trove CLASSIFIER is a separate sub-channel from it.

Run:  python3 -I gate2.py <clones-dir>
"""
import json
import os
import re
import sys
import hashlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gate
from gate import (  # noqa: E402  - reuse the measured primitives unchanged
    LICENCE_FILENAMES, GRANT_RANK, identify_text, normalise_licence_text, sha12,
)

# C3: a claim carrying one of these qualifiers is about an asset that is NOT
# the repository's code, so it must not be compared against the code channel.
NON_CODE_SCOPES = ("data", "dataset", "content", "corpus", "textbook",
                   "datos", "conteudo", "conteúdo", "docs")
# C3b: a PATH- or VERSION-scoped claim. These contain '_' or '.', so a \b-anchored
# word match fails on them ('legacy_reference' never matches \blegacy\b). Matched
# as substrings instead, which is what a path is.
# C3c: "/" alone was WRONG here. A markdown link target is full of slashes, so
# '[MIT](https://github.com/o/r/blob/main/LICENSE)' was read as a path-scoped
# claim and the repository's ONLY code claim was suppressed. That is a false
# NEGATIVE in a licence detector, which is strictly worse than a false positive.
# Fix: URLs are stripped before scope matching, and a path now has to LOOK like
# one -- backticked and slash-terminated, e.g. `legacy_reference/`.
NON_CODE_PATH_SCOPES = ("legacy_reference", "legacy", "1.x", "vendor",
                        "third_party", "third-party", "earlier releases")
PATH_SCOPE_RE = re.compile(r'`[^`\s]*/[^`]*`')
URL_RE = re.compile(r'\]\([^)]*\)|https?://\S+')


def unescape_shield(tok):
    """C1. shields.io: '--' is a literal '-', '%20' is a space."""
    t = tok.replace("%20", " ").replace("%2F", "/")
    # protect the literal-dash escape, collapse separators, then restore
    t = t.replace("--", "\x00")
    t = t.replace(" ", "-")
    t = t.replace("\x00", "-")
    return t


def spdx_token(tok):
    """C2. Accept the exact SPDX suffixes the vocabulary was missing."""
    if not tok:
        return None
    t = unescape_shield(str(tok).strip().strip('"'))
    t = re.sub(r"\s+", "-", t.replace("_", "-")).strip("-")
    up = t.upper()
    base = re.sub(r"-(?:OR-LATER|ONLY)$", "", up)
    table = {
        "MIT": "MIT", "ISC": "ISC",
        "APACHE-2.0": "Apache-2.0", "APACHE-2": "Apache-2.0",
        "APACHE-LICENSE-2.0": "Apache-2.0",
        "BSD-3-CLAUSE": "BSD-3-Clause", "BSD-2-CLAUSE": "BSD-2-Clause",
        "GPL-3.0": "GPL-3.0", "GPLV3": "GPL-3.0",
        "AGPL-3.0": "AGPL-3.0", "AGPLV3": "AGPL-3.0",
        "LGPL-3.0": "LGPL-3.0", "MPL-2.0": "MPL-2.0",
        "CC0-1.0": "CC0-1.0", "UNLICENSE": "Unlicense",
        "CC-BY-4.0": "CC-BY-4.0", "CC-BY-SA-4.0": "CC-BY-SA-4.0",
        "MIT-LICENSE": "MIT", "APACHE-SOFTWARE-LICENSE": "Apache-2.0",
        # C5: trove classifiers are PROSE, not SPDX ids.
        "APACHE-SOFTWARE": "Apache-2.0",
        "GNU-GENERAL-PUBLIC-(GPL)": "GPL-3.0",
        "BSD": "BSD-3-Clause", "THE-UNLICENSE-(UNLICENSE)": "Unlicense",
    }
    if base in table:
        return table[base]
    if base.startswith("CC-BY-SA"):
        return "CC-BY-SA-4.0"
    if base.startswith("CC-BY"):
        return "CC-BY-4.0"
    return "UNKNOWN"


def read_file_channel(root):
    for name in LICENCE_FILENAMES:
        p = os.path.join(root, name)
        if os.path.isfile(p):
            raw = open(p, "rb").read()
            text = raw.decode("utf-8", "replace")
            spdx = identify_text(text)
            norm = normalise_licence_text(text, spdx)
            return {"present": True, "filename": name, "spdx": spdx,
                    "bytes": len(raw), "sha12": sha12(raw),
                    "norm_bytes": len(norm.encode()),
                    "norm_sha12": sha12(norm.encode())}
    return {"present": False, "filename": None, "spdx": "NONE", "bytes": 0,
            "sha12": None, "norm_bytes": 0, "norm_sha12": None}


def read_manifest_channel(root):
    """C4: separate VALUE, POINTER and CLASSIFIER sub-channels."""
    out = []
    pj = os.path.join(root, "package.json")
    if os.path.isfile(pj):
        try:
            d = json.load(open(pj, encoding="utf-8", errors="replace"))
            lic = d.get("license") or d.get("licence")
            if isinstance(lic, dict):
                lic = lic.get("type")
            out.append({"file": "package.json", "kind": "VALUE", "declared": lic,
                        "spdx": spdx_token(lic) if lic else "NONE"})
        except Exception as e:
            out.append({"file": "package.json", "kind": "VALUE", "declared": None,
                        "spdx": "UNKNOWN", "error": type(e).__name__})
    pt = os.path.join(root, "pyproject.toml")
    if os.path.isfile(pt):
        txt = open(pt, encoding="utf-8", errors="replace").read()
        m = re.search(r'(?m)^\s*license\s*=\s*(.+)$', txt)
        if m:
            v = m.group(1).strip()
            if re.search(r'file\s*=', v):
                out.append({"file": "pyproject.toml", "kind": "POINTER",
                            "declared": v[:60], "spdx": "POINTER"})
            else:
                mm = re.search(r'text\s*=\s*"([^"]+)"', v) or re.match(r'"([^"]+)"', v)
                if mm:
                    out.append({"file": "pyproject.toml", "kind": "VALUE",
                                "declared": mm.group(1),
                                "spdx": spdx_token(mm.group(1))})
        mm = re.search(r'License :: OSI Approved :: ([^"\']+)', txt)
        if mm:
            tok = mm.group(1).strip()
            tok = re.sub(r'\s*License$', '', tok)
            out.append({"file": "pyproject.toml", "kind": "CLASSIFIER",
                        "declared": mm.group(1).strip(), "spdx": spdx_token(tok)})
    return out


def read_readme_channel(root):
    """C1 + C3: unescape badges, and record a scoped claim as SCOPED."""
    for name in ("README.md", "readme.md", "README.MD", "README.rst", "README"):
        p = os.path.join(root, name)
        if not os.path.isfile(p):
            continue
        txt = open(p, encoding="utf-8", errors="replace").read()
        code_claims, scoped_claims = [], []
        for m in re.finditer(
                r'(?:license|licence)-([A-Za-z0-9.%+_\- ]+?)-'
                r'(?:blue|green|brightgreen|yellow|orange|red|lightgrey|informational)',
                txt, re.I):
            s = spdx_token(m.group(1))
            if s and s != "UNKNOWN":
                code_claims.append(s)
        m = re.search(r'(?mi)^#{1,6}\s*(?:\d+\.?\s*)?(?:license|licence|licensing)\b(.{0,500})',
                      txt, re.S)
        section = m.group(1) if m else ""
        for sent in re.split(r'(?<=[.\n])', section):
            if not sent.strip():
                continue
            bare = URL_RE.sub(" ", sent)          # C3c
            low = bare.lower()
            scoped = (any(re.search(r'\b' + re.escape(w) + r'\b', low)
                          for w in NON_CODE_SCOPES)
                      or any(w in low for w in NON_CODE_PATH_SCOPES)
                      or bool(PATH_SCOPE_RE.search(bare)))
            for pat, spdx in (
                (r'\bAGPL[- ]?3', "AGPL-3.0"), (r'\bLGPL[- ]?3', "LGPL-3.0"),
                (r'\bGPL[- ]?3|GPLv3', "GPL-3.0"),
                (r'Apache[ -]?(?:License[, ]*)?(?:Version )?2', "Apache-2.0"),
                (r'CC[ -]?BY[ -]?SA', "CC-BY-SA-4.0"),
                (r'CC[ -]?BY(?![ -]?SA)', "CC-BY-4.0"),
                (r'\bCC0\b', "CC0-1.0"), (r'\bUnlicense\b', "Unlicense"),
                (r'\bBSD[ -]?3', "BSD-3-Clause"), (r'\bISC\b', "ISC"),
                (r'\bMIT\b', "MIT"),
            ):
                if re.search(pat, sent, re.I):
                    (scoped_claims if scoped else code_claims).append(spdx)
                    break

        def dedup(xs):
            seen, out = set(), []
            for x in xs:
                if x not in seen:
                    seen.add(x)
                    out.append(x)
            return out
        return {"file": name, "claims": dedup(code_claims),
                "scoped_claims": dedup(scoped_claims)}
    return {"file": None, "claims": [], "scoped_claims": []}


def audit(root):
    f = read_file_channel(root)
    man = read_manifest_channel(root)
    rd = read_readme_channel(root)

    ch = {}
    if f["present"]:
        ch["FILE"] = {f["spdx"]}
    mv = {m["spdx"] for m in man
          if m["kind"] in ("VALUE", "CLASSIFIER")
          and m["spdx"] not in (None, "NONE", "POINTER")}
    if mv:
        ch["MANIFEST"] = mv
    if rd["claims"]:
        ch["README"] = set(rd["claims"])

    distinct = set()
    for v in ch.values():
        distinct |= v
    contradiction = len(distinct) > 1

    direction = None
    if contradiction:
        # C6: taking max() across FILE and README was WRONG and wrong in the
        # OPTIMISTIC direction -- a README that misnames the licence could mask a
        # restrictive FILE, so a BUSL-1.1 file under an MIT manifest and an MIT
        # README came out "same rank". The FILE is the operative grant whenever
        # one exists; the README is a claim ABOUT it. Compare the machine channel
        # against the operative grant, and report a wrong README separately.
        mach = [GRANT_RANK.get(v, 0) for v in ch.get("MANIFEST", ())]
        operative = "FILE" if "FILE" in ch else "README"
        hum = [GRANT_RANK.get(v, 0) for v in ch.get(operative, ())]
        if mach and hum:
            direction = ("PERMISSIVE" if max(mach) > max(hum)
                         else "RESTRICTIVE" if max(mach) < max(hum)
                         else "SAME-RANK-DIFFERENT-LICENCE")
        else:
            direction = "SINGLE-SIDED"

    return {"file_channel": f, "manifest_channel": man, "readme_channel": rd,
            "channels_present": sorted(ch), "distinct_licences": sorted(distinct),
            "contradiction": contradiction, "direction": direction,
            "has_manifest": bool(man),
            "no_file_but_declared": (not f["present"]) and bool(mv or rd["claims"]),
            "scoped_second_licence": bool(rd["scoped_claims"]),
            "operative_grant": f["spdx"] if f["present"] else "(no file)",
            "not_open_source": f["spdx"] in gate.NOT_OPEN_SOURCE,
            "readme_misnames_the_file": bool(
                f["present"] and rd["claims"] and f["spdx"] not in rd["claims"])}


def main(clones_dir):
    rows = {}
    for d in sorted(os.listdir(clones_dir)):
        root = os.path.join(clones_dir, d)
        if os.path.isdir(root):
            rows[d.replace("__", "/")] = audit(root)
    print(json.dumps(rows, indent=1, sort_keys=True, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/p1103clones")
