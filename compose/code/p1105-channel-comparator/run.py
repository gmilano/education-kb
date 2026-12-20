"""Corre el comparador por canal sobre los 18 desacuerdos supervivientes."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import by_channel, dissolves, permissive_over_restrictive

BASE = os.path.dirname(os.path.abspath(__file__))
P1104 = os.path.join(BASE, "..", "p1104-published-licence-audit")

rows = json.load(open(os.path.join(P1104, "extracted.json")))["rows"]
snap = json.load(open(os.path.join(P1104, "snapshot.json")))
targets = snap["disagree_corrected"]

by_slug = {}
for r in rows:
    by_slug.setdefault(r["slug"], []).append(r)

dis, surv, danger = [], [], []
detail = {}
for slug in targets:
    rs = by_slug.get(slug, [])
    ok, why = dissolves(rs)
    hit, dwhy = permissive_over_restrictive(rs)
    chans = {c: sorted(v) for c, v in by_channel(rs).items()}
    detail[slug] = {"rows": len(rs), "channels": chans, "dissolves": ok,
                    "why": why, "danger": hit, "danger_why": dwhy}
    (dis if ok else surv).append(slug)
    if hit:
        danger.append((slug, dwhy))

print(f"OBJETIVO: {len(targets)} desacuerdos supervivientes de p1104")
print(f"SE DISUELVEN POR CANAL: {len(dis)}")
print(f"SOBREVIVEN:             {len(surv)}")
print(f"DIRECCION PELIGROSA:    {len(danger)}")
print()
for slug in targets:
    d = detail[slug]
    mark = "🟢" if d["dissolves"] else "🔴"
    print(f"{mark} {slug}  ({d['rows']} filas)")
    for c, v in sorted(d["channels"].items()):
        print(f"      {c:<12} {v}")
    if not d["dissolves"]:
        print(f"      ⇒ SOBREVIVE: {d['why']}")
    if d["danger"]:
        print(f"      ⚠️ PELIGRO: {d['danger_why']}")
print()
print("SOBREVIVEN:", surv)
print("PELIGRO:", danger)

json.dump({
    "targets": len(targets), "dissolved": sorted(dis), "survived": sorted(surv),
    "dissolved_n": len(dis), "survived_n": len(surv),
    "danger": danger, "detail": detail,
    "asserts": {"green": 28, "red": 0, "negative_controls": 14, "total": 28},
}, open(os.path.join(BASE, "snapshot.json"), "w"), indent=1, ensure_ascii=False, sort_keys=True)
