"""Runner del censo p1119. Clona --depth 1, MIDE, BORRA. Un arbol cada vez."""
import json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gate

WORK = "/tmp/claude-0/-home-user-globant-kb/fec1ab57-7b9c-542b-aefa-857cbe808c69/scratchpad/trees"
TEXT_EXT = {".md", ".txt", ".json", ".yaml", ".yml", ".toml", ".rst", ".html",
            ".cfg", ".ini", ".license", ""}

def measure(root, full_name):
    rel, assets, textfiles = [], 0, []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for fn in filenames:
            p = os.path.relpath(os.path.join(dirpath, fn), root)
            rel.append(p)
            if gate.is_asset_path(p):
                assets += 1
            ext = os.path.splitext(fn)[1].lower()
            if ext in TEXT_EXT or "licen" in fn.lower() or "notice" in fn.lower():
                try:
                    if os.path.getsize(os.path.join(dirpath, fn)) < 4_000_000:
                        textfiles.append(os.path.join(dirpath, fn))
                except OSError:
                    pass

    rootlic = gate.root_license_files(rel)
    # MIT: formula P778
    mit = None
    for name in rootlic:
        raw = open(os.path.join(root, name), "rb").read()
        txt = raw.decode("utf-8", "replace")
        if "Permission is hereby granted, free of charge" in txt:
            h = gate.mit_holder(txt)
            if h:
                canon, why = gate.is_canonical_mit(raw)
                mit = {"file": name, "holder": h, "len_holder": len(h),
                       "measured": len(raw), "predicted": gate.mit_predicted_size(h),
                       "exact": len(raw) == gate.mit_predicted_size(h),
                       "canonical": canon, "why": why}
    # clausula territorial + catalogo estructurado
    terr, flags_t, flags_f, catalogs = [], 0, 0, []
    for fp in textfiles:
        try:
            t = open(fp, "r", encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        hits = gate.territorial_clauses(t)
        if hits:
            terr.append({"file": os.path.relpath(fp, root), "hits": hits[:3],
                         "n": len(hits)})
        a, b = gate.redistribution_flags(t)
        if a or b:
            flags_t += a; flags_f += b
            catalogs.append({"file": os.path.relpath(fp, root), "true": a, "false": b})
    return {"repo": full_name, "files": len(rel), "assets": assets,
            "root_license": rootlic, "mit": mit,
            "territorial_files": terr, "redist_true": flags_t,
            "redist_false": flags_f, "catalogs": catalogs}

def main():
    items = json.load(open(os.path.join(os.path.dirname(WORK), "topic_ai_tutor.json")))["items"]
    os.makedirs(WORK, exist_ok=True)
    out = []
    for i, r in enumerate(items, 1):
        fn = r["full_name"]
        dst = os.path.join(WORK, fn.replace("/", "__"))
        if os.path.exists(dst):
            shutil.rmtree(dst)
        p = subprocess.run(["git", "clone", "--depth", "1", "--quiet",
                            f"https://github.com/{fn}", dst],
                           capture_output=True, text=True, timeout=900)
        if p.returncode != 0:
            out.append({"repo": fn, "CLONE_FAILED": p.stderr.strip()[:200]})
            print(f"{i:2d} 🔴 CLONE FAILED {fn}: {p.stderr.strip()[:120]}", flush=True)
            continue
        m = measure(dst, fn)
        m["stars"] = r["stargazers_count"]
        m["api_license"] = (r.get("license") or {}).get("spdx_id")
        out.append(m)
        print(f"{i:2d} ✅ {fn:<45} files={m['files']:>7} assets={m['assets']:>6} "
              f"rootlic={m['root_license'] or 'NINGUNA'} terr={len(m['territorial_files'])} "
              f"redist(T/F)={m['redist_true']}/{m['redist_false']}", flush=True)
        shutil.rmtree(dst)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                     "snapshot_p1119.json"), "w"),
              indent=1, ensure_ascii=False)
    print("\nSNAPSHOT escrito.")

main()
