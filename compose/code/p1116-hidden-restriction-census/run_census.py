import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import classify, is_restriction  # noqa: E402

ROOT = "/home/user/audit78"
REPOS = {
    "moodle/moodle": "moodle_moodle",
    "ILIAS-eLearning/ILIAS": "ILIAS-eLearning_ILIAS",
    "Lumieducation/H5P-Nodejs-library": "Lumieducation_H5P-Nodejs-library",
    "GibbonEdu/core": "gibbon-nc",
    "plastic-labs/tutor-gpt": "plastic-labs_tutor-gpt",
    "openedx/edx-platform": "openedx_edx-platform",
    "sakaiproject/sakai": "sakaiproject_sakai",
    "HugeCatLab/ChatTutor": "HugeCatLab_ChatTutor",
}
# 🔴 CORRECCION DENTRO DEL PASE (mina `#387`). La primera version anclaba la
# palabra al PRINCIPIO del nombre base y perdio **0 de 86** ficheros de
# `sakai/licenses/`, que se llaman `<artefacto>.license.txt`. El sufijo es
# justamente donde se recogen las concesiones de TERCEROS.
NAME = re.compile(
    r"(^|/)("
    r"(LICEN[CS]E|COPYING|COPYRIGHT|NOTICE|UNLICENSE)([._-][A-Za-z0-9.]+)?"
    r"|[A-Za-z0-9._+-]*[._-](LICEN[CS]E|COPYING|NOTICE)(\.[A-Za-z0-9]+)*"
    r")$",
    re.I,
)

out = {}
for slug, d in REPOS.items():
    base = os.path.join(ROOT, d)
    lic = []
    for dp, dns, fns in os.walk(base):
        if ".git" in dp.split(os.sep):
            continue
        for fn in fns:
            p = os.path.join(dp, fn)
            if NAME.search(os.path.relpath(p, base)):
                lic.append(p)
    verdicts, restrictions = {}, []
    for p in lic:
        try:
            with open(p, encoding="utf-8", errors="replace") as fh:
                t = fh.read()
        except OSError:
            continue
        v = classify(t)
        verdicts[v] = verdicts.get(v, 0) + 1
        if is_restriction(v):
            restrictions.append((os.path.relpath(p, base), v, len(t)))
    fams = {k: v for k, v in verdicts.items()
            if k not in ("UNKNOWN", "PICKER", "PROPRIETARY", "NONCOMMERCIAL")}
    out[slug] = {
        "licence_files": len(lic),
        "distinct_families": len(fams),
        "families": dict(sorted(fams.items())),
        "other": {k: verdicts[k] for k in ("UNKNOWN", "PICKER") if k in verdicts},
        "restrictions": sorted(restrictions),
        "has_hidden_restriction": bool(restrictions),
    }

print(f"{'REPO':<34}{'LICFILES':>9}{'FAMILIES':>9}{'RESTRICT':>9}")
for k, v in out.items():
    print(f"{k:<34}{v['licence_files']:>9}{v['distinct_families']:>9}"
          f"{len(v['restrictions']):>9}")
print()
n = len(out)
hid = sum(1 for v in out.values() if v["has_hidden_restriction"])
plur = sum(1 for v in out.values() if v["distinct_families"] >= 3)
print(f"TOTAL arboles            : {n}")
print(f"con RESTRICCION OCULTA   : {hid}  ({hid}/{n})")
print(f"con PLURALIDAD (>=3 fam) : {plur}  ({plur}/{n})")
print()
for k, v in out.items():
    if v["restrictions"]:
        print(f"!! {k}")
        for path, verdict, nbytes in v["restrictions"]:
            print(f"     {verdict:<12} {nbytes:>7} B  {path}")
with open("snapshot.json", "w") as fh:
    json.dump(out, fh, indent=1, sort_keys=True)
print("\nsnapshot.json escrito")
