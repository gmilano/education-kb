#!/usr/bin/env python3
# p1138 / N3 en python3 -I: segundo instrumento, independiente de sed/tr.
# Separa TRANSCRIPCION (comillas tipograficas, caja de (C)/(c)/(c), esquema http/https)
# de TEXTO (secuencia de palabras del articulado).
import re, sys, hashlib, pathlib

COPY = re.compile(r'[Cc]opyright\s*(\([CcС]\)|\u00a9|[0-9])')
RIGHTS = re.compile(r'[Aa]ll rights reserved')
APPENDIX = re.compile(r'APPENDIX: How to apply')

def lines_n1(text):
    out = []
    for ln in text.split('\n'):
        if 'Copyright (c)' in ln or re.search(r'[Cc]opyright [0-9]', ln): continue
        if RIGHTS.search(ln): continue
        if APPENDIX.search(ln): break
        out.append(ln)
    return out

def lines_n3(text):
    out = []
    for ln in text.split('\n'):
        if COPY.search(ln) or RIGHTS.search(ln): continue
        if APPENDIX.search(ln): break
        out.append(ln)
    return out

def fold(s):
    s = s.replace('\u201c','"').replace('\u201d','"')
    s = s.replace('\u2018',"'").replace('\u2019',"'")
    s = s.replace('http://','https://')
    return s

def words(path, which):
    t = pathlib.Path(path).read_text(encoding='utf-8', errors='replace')
    ls = lines_n1(t) if which=='n1' else lines_n3(t)
    s = '\n'.join(ls)
    if which=='n3': s = fold(s)
    return s.split()

if __name__ == '__main__':
    mode, canon = sys.argv[1], sys.argv[2]
    cw = words(canon, mode)
    print(f"CANONICO {pathlib.Path(canon).name}: NS={len(cw)}")
    tot=inc=fail=0; fails=[]
    for p in sys.argv[3:]:
        tot+=1
        w = words(p, mode)
        if len(w)!=len(cw): continue
        inc+=1
        if w!=cw:
            fail+=1
            d=[(i,a,b) for i,(a,b) in enumerate(zip(w,cw)) if a!=b][:3]
            fails.append((pathlib.Path(p).stem, d))
    print(f"  concesiones={tot}  en-constante={inc}  FALLOS_REALES={fail}")
    for s,d in fails: print(f"    {s} :: " + "; ".join(f"pos{i}: '{a}' vs '{b}'" for i,a,b in d))
