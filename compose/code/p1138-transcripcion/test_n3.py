#!/usr/bin/env python3
"""Puerta de este pase. Corre con: python3 -I test_n3.py"""
import sys, pathlib, importlib.util
H = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("n3", H/"n3.py"); n3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(n3)
R = []
def chk(name, got, want):
    ok = got == want; R.append(ok)
    print(("  OK   " if ok else "  ROJO ") + f"{name}: {got!r}" + ("" if ok else f" (esperado {want!r})"))

FX = H/"fixtures"
# G1: las 4 constantes canonicas bajo N1
for fam, want in [("MIT",164),("BSD-3-Clause",216),("Apache-2.0",1413),("GPL-3.0-only",5644)]:
    chk(f"G1 NS_N1 {fam}", len(n3.words(FX/f"canon_{fam}.txt","n1")), want)
# G2: los DOS emisores Apache difieren en bytes y NO en secuencia de palabras
a = n3.words(FX/"canon_apache_org.txt","n1"); b = n3.words(FX/"canon_Apache-2.0.txt","n1")
chk("G2 Apache dos emisores, misma secuencia", a == b, True)
chk("G2b Apache dos emisores, bytes distintos",
    (FX/"canon_apache_org.txt").read_bytes() != (FX/"canon_Apache-2.0.txt").read_bytes(), True)
# G3: control NEGATIVO, Apache no casa con MIT
chk("G3 control negativo", n3.words(FX/"canon_Apache-2.0.txt","n3") == n3.words(FX/"canon_MIT.txt","n3"), False)
# G4: N1 NO borra 'Copyright (C)' ni 'Copyright ©'; N3 SI  <- el defecto de este pase
p = H/".probe.txt"
p.write_text("Copyright (c) 2024 A\nCopyright (C) 2024 A\nCopyright \u00a9 2024 A\nCopyright 2024 A\nBODY\n", encoding="utf-8")
chk("G4 N1 deja en pie 2 de 4 formas", sum(1 for l in n3.lines_n1(p.read_text(encoding='utf-8')) if 'opyright' in l), 2)
chk("G4b N3 deja en pie 0 de 4 formas", sum(1 for l in n3.lines_n3(p.read_text(encoding='utf-8')) if 'opyright' in l), 0)
p.unlink()
# G5: el apendice de GPL SOBREVIVE a N1 (el sed solo borra el de Apache)
chk("G5 apendice GPL sobrevive a N1",
    any("How to Apply These Terms" in l for l in n3.lines_n1((FX/"canon_GPL-3.0-only.txt").read_text(encoding='utf-8'))), True)
print(("TODO VERDE" if all(R) else "HAY ROJOS") + f"  ({sum(R)}/{len(R)})")
sys.exit(0 if all(R) else 1)
