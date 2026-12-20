#!/usr/bin/env python3
"""Executable gate for p1103. Run: python3 -I test_gate.py [clones-dir]

Every assertion below is a REGRESSION test for a defect this pass actually
hit, or a NEGATIVE CONTROL that must stay unflagged. The negative controls
matter more than the positives here: the whole finding of this pass is that
the first version of this instrument flagged four repositories that were being
MORE precise than average, and later suppressed one that was correct.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gate          # noqa: E402
import gate2         # noqa: E402

PASS, FAIL = [], []


def check(name, cond, detail=""):
    (PASS if cond else FAIL).append(name)
    print(("  OK   " if cond else "  FAIL ") + name + ((" :: " + detail) if detail else ""))


print("== A. instrument defects found by HAND ADJUDICATION, as regressions ==")

# A1 SHIELDS-ESCAPE: '--' is a literal '-' in a shields.io badge.
check("A1 shields '--' unescapes to '-'",
      gate2.spdx_token("CC%20BY--SA%204.0") == "CC-BY-SA-4.0",
      gate2.spdx_token("CC%20BY--SA%204.0"))
# A1b the OLD code got this wrong -- keep the proof of the defect.
check("A1b old mapper DID mis-read it (defect is real, not imagined)",
      gate._spdx_from_token("CC%20BY--SA%204.0".replace("%20", "-")) == "CC-BY-4.0")

# A2 SPDX-SUFFIX
check("A2 'AGPL-3.0-or-later' is AGPL-3.0",
      gate2.spdx_token("AGPL-3.0-or-later") == "AGPL-3.0")
check("A2b 'GPL-3.0-only' is GPL-3.0",
      gate2.spdx_token("GPL-3.0-only") == "GPL-3.0")
check("A2c old mapper returned UNKNOWN for the -or-later form",
      gate._spdx_from_token("AGPL-3.0-or-later") == "UNKNOWN")

# A5 trove classifier prose
check("A5 classifier 'Apache Software' is Apache-2.0",
      gate2.spdx_token("Apache Software") == "Apache-2.0")

print("== B. the normaliser (64-L2 / 65-P7) ==")
MIT_A = ('MIT License\n\nCopyright (c) 2026 Alice\n\n'
         'Permission is hereby granted, free of charge, to any person\n')
MIT_B = ('MIT License\n\nCopyright (c) 2024 A Very Much Longer Holder Name, Inc.\n\n\n'
         'Permission is hereby granted,   free of charge, to any person\n')
check("B1 two MIT texts with different holders collapse",
      gate.normalise_licence_text(MIT_A, "MIT") == gate.normalise_licence_text(MIT_B, "MIT"))
check("B2 and they did NOT agree on raw bytes (so the collapse is doing work)",
      len(MIT_A) != len(MIT_B))
check("B3 normaliser keeps the grant sentence",
      "Permission is hereby granted" in gate.normalise_licence_text(MIT_A, "MIT"))
# NEGATIVE CONTROL: the normaliser must NOT collapse two DIFFERENT grants.
check("B4 NEGATIVE CONTROL: MIT does not collapse into Apache-2.0",
      gate.normalise_licence_text(MIT_A, "MIT")
      != gate.normalise_licence_text("Apache License\nVersion 2.0, January 2004\n", "Apache-2.0"))
# NEGATIVE CONTROL: an EDITED grant must not collapse into the canonical one.
check("B5 NEGATIVE CONTROL: a word-level edit survives normalisation",
      gate.normalise_licence_text("submitted to Licensor for inclusion", "Apache-2.0")
      != gate.normalise_licence_text("submitted to the Licensor for inclusion", "Apache-2.0"))

print("== C. identification from served text ==")
check("C1 Apache-2.0 identified from its own header",
      gate.identify_text("Apache License\nVersion 2.0, January 2004\n") == "Apache-2.0")
check("C2 AGPL beats GPL (ordering)",
      gate.identify_text("GNU AFFERO GENERAL PUBLIC LICENSE") == "AGPL-3.0")
check("C3 NEGATIVE CONTROL: prose with no grant is UNKNOWN, not MIT",
      gate.identify_text("This project is awesome. See the website.") == "UNKNOWN")

clones = sys.argv[1] if len(sys.argv) > 1 else "/tmp/p1103clones"
if not os.path.isdir(clones):
    print("\n(clones absent -- live-corpus assertions skipped)")
else:
    rows = {d.replace("__", "/"): gate2.audit(os.path.join(clones, d))
            for d in sorted(os.listdir(clones))
            if os.path.isdir(os.path.join(clones, d))}
    contras = sorted(k for k, v in rows.items() if v["contradiction"])

    print("== D. live corpus: the three REAL contradictions ==")
    check("D1 exactly 3 contradictions after correction", len(contras) == 3, str(contras))
    check("D2 claude-education-skills: no file, ISC manifest vs CC-BY-SA README",
          rows["JoyTim-777/claude-education-skills"]["contradiction"]
          and rows["JoyTim-777/claude-education-skills"]["direction"] == "PERMISSIVE")
    check("D3 open-tutor-ai-CE: BSD-3 file vs MIT classifier",
          set(rows["Open-TutorAi/open-tutor-ai-CE"]["distinct_licences"]) == {"BSD-3-Clause", "MIT"})
    check("D4 SomaAI: Apache file vs MIT README",
          set(rows["Rwanda-AI-Network/SomaAI"]["distinct_licences"]) == {"Apache-2.0", "MIT"})
    check("D5 only ONE contradiction points permissive (65-P5 FAILED, and is recorded as failed)",
          sum(1 for k in contras if rows[k]["direction"] == "PERMISSIVE") == 1)

    print("== E. NEGATIVE CONTROLS: repositories that must stay UNFLAGGED ==")
    for nm, why in (
        ("GarethManning/education-agent-skills", "badge escaping (A1)"),
        ("andikadevs/pddikti", "SPDX -or-later (A2)"),
        ("SidneyBissoli/uis-mcp-server", "code-vs-DATA licence (C3)"),
        ("krzysztofbury/librus-mcp", "path-scoped legacy subtree (C3b)"),
        ("HKUDS/DeepTutor", "all three channels agree"),
        ("OmarAxis/meska-brain", "all three channels agree"),
    ):
        check("E %-42s unflagged [%s]" % (nm, why), not rows[nm]["contradiction"],
              str(rows[nm]["distinct_licences"]))

    print("== F. NEGATIVE CONTROL on the SCOPE rule (false negatives are worse) ==")
    check("F1 blockhand-mcp's MIT survives a markdown link full of slashes",
          rows["gjlmotea/blockhand-mcp"]["readme_channel"]["claims"] == ["MIT"]
          and not rows["gjlmotea/blockhand-mcp"]["scoped_second_licence"])
    check("F2 the scope rule still fires where it SHOULD (uis + librus only)",
          sorted(k for k, v in rows.items() if v["scoped_second_licence"])
          == ["SidneyBissoli/uis-mcp-server", "krzysztofbury/librus-mcp"])

    print("== G. corpus-level facts asserted, not narrated ==")
    check("G1 20 repositories audited", len(rows) == 20, str(len(rows)))
    check("G2 >=5 carry a manifest (65-P1 premise)",
          sum(1 for v in rows.values() if v["has_manifest"]) >= 5,
          str(sum(1 for v in rows.values() if v["has_manifest"])))
    check("G3 exactly 1 has no licence file at all (65-P4 FAILED: predicted >=3)",
          sum(1 for v in rows.values() if not v["file_channel"]["present"]) == 1)
    ap = [v["file_channel"] for v in rows.values() if v["file_channel"]["spdx"] == "Apache-2.0"]
    check("G4 Apache-2.0: >=3 distinct RAW byte counts (65-P7 first half)",
          len({f["bytes"] for f in ap}) >= 3, str(sorted({f["bytes"] for f in ap})))
    check("G5 Apache-2.0: <=2 normalised classes (65-P7 second half)",
          len({f["norm_sha12"] for f in ap}) <= 2,
          str(len({f["norm_sha12"] for f in ap})))
    mit = [v["file_channel"] for v in rows.values() if v["file_channel"]["spdx"] == "MIT"]
    check("G6 MIT: 10 raw byte counts collapse to exactly ONE normalised class",
          len({f["bytes"] for f in mit}) > 1 and len({f["norm_sha12"] for f in mit}) == 1,
          "raw=%d norm=%d" % (len({f["bytes"] for f in mit}), len({f["norm_sha12"] for f in mit})))
    check("G7 DeepTutor is the single Apache outlier, by EDITED GRANT TEXT not whitespace",
          rows["HKUDS/DeepTutor"]["file_channel"]["norm_sha12"]
          != rows["OmarAxis/meska-brain"]["file_channel"]["norm_sha12"])


# ---------------------------------------------------------------------------
# H. BUSL-1.1, added after the new-candidate leg of this same pass found a
#    repository declaring MIT in package.json over a Business Source License
#    file. These assertions exist so the next pass cannot lose that detection.
# ---------------------------------------------------------------------------
print("== H. BUSL-1.1: source-available is NOT open source ==")
BUSL = ("# Business Source License 1.1\n\nLicensor: X\nAdditional Use Grant: "
        "non-production evaluation and internal testing only.\nChange Date: 2029-01-01\n"
        "Change License: MIT\n")
_check = check
_check("H1 BUSL-1.1 identified from its own text",
       gate.identify_text(BUSL) == "BUSL-1.1", gate.identify_text(BUSL))
_check("H2 BUSL-1.1 is NOT mistaken for its own Change License (MIT)",
       gate.identify_text(BUSL) != "MIT")
_check("H3 BUSL-1.1 ranks 0 -- below every copyleft licence",
       gate.GRANT_RANK["BUSL-1.1"] == 0
       and gate.GRANT_RANK["BUSL-1.1"] < gate.GRANT_RANK["AGPL-3.0"])
_check("H4 BUSL-1.1 is listed as not-open-source, kept apart from 'unknown'",
       "BUSL-1.1" in gate.NOT_OPEN_SOURCE and "UNKNOWN" not in gate.NOT_OPEN_SOURCE)
_check("H5 a BUSL file against an MIT manifest is a PERMISSIVE-direction contradiction",
       gate.GRANT_RANK["MIT"] > gate.GRANT_RANK["BUSL-1.1"])


# ---------------------------------------------------------------------------
# I. C7, found on OpenEMIS/core -- the most consequential foundational repo of
#    this pass. GPL-2.0's closing section MENTIONS the LGPL, and a whole-document
#    substring match therefore called it LGPL-3.0: more permissive than the truth.
# ---------------------------------------------------------------------------
print("== I. a licence text that MENTIONS another licence ==")
GPL2_WITH_LGPL_MENTION = (
    "                    GNU GENERAL PUBLIC LICENSE\n"
    "                       Version 2, June 1991\n\n"
    "  Copyright (C) 1989, 1991 Free Software Foundation, Inc.\n"
    + ("  preamble filler line\n" * 40) +
    "  If you want to permit linking proprietary applications with the\n"
    "library, use the GNU Lesser General Public License instead of this License.\n")
check("I1 GPL-2.0 is identified as GPL-2.0, not as the licence it mentions",
      gate.identify_text(GPL2_WITH_LGPL_MENTION) == "GPL-2.0",
      gate.identify_text(GPL2_WITH_LGPL_MENTION))
check("I2 NEGATIVE CONTROL: a real LGPL-3.0 header still reads LGPL-3.0",
      gate.identify_text("GNU LESSER GENERAL PUBLIC LICENSE\n Version 3, 29 June 2007") == "LGPL-3.0")
check("I3 NEGATIVE CONTROL: a real GPL-3.0 header still reads GPL-3.0",
      gate.identify_text("GNU GENERAL PUBLIC LICENSE\n Version 3, 29 June 2007") == "GPL-3.0")
check("I4 NEGATIVE CONTROL: AGPL still beats both",
      gate.identify_text("GNU AFFERO GENERAL PUBLIC LICENSE\n Version 3, 19 November 2007") == "AGPL-3.0")
check("I5 the mis-read was in the PERMISSIVE direction (why it matters)",
      gate.GRANT_RANK["LGPL-3.0"] > gate.GRANT_RANK["GPL-2.0"])

print("\n%d PASS / %d FAIL / %d assertions" % (len(PASS), len(FAIL), len(PASS) + len(FAIL)))
if FAIL:
    print("RED:", FAIL)
sys.exit(1 if FAIL else 0)
