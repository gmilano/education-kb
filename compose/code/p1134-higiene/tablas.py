# p1134: puerta de tablas CORREGIDA. Las dos versiones anteriores fallaron en sentidos OPUESTOS
# sobre tablas INDENTADAS: una normalizaba el separador y no la fila (falso positivo),
# la otra no normalizaba ninguno (falso negativo). Esta normaliza AMBOS.
import re, sys, os
sep = re.compile(r'^\|[-: |]+\|$')
def scan(files, etiqueta):
    s=c=f=sf=0; malas=[]
    for fn in files:
        try: ls = open(fn, encoding='utf-8', errors='replace').read().split('\n')
        except OSError: continue
        for i,l in enumerate(ls):
            if sep.match(l.strip()):
                s+=1
                if i>0 and ls[i-1].strip().startswith('|'): c+=1
                n=0; j=i+1
                while j<len(ls) and ls[j].strip().startswith('|'): n+=1; j+=1
                f+=n
                if n==0: sf+=1; malas.append(f"{fn}:{i+1}")
    print(f"{etiqueta}: separadores={s} cabeceras={c} filas_de_datos={f} TABLAS_SIN_FILA={sf}")
    for m in malas: print("   SIN FILA ->", m)
    return sf
LIVE="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md compose/predicciones_p1134.md".split()
todos=[os.path.join(r,n) for r,d,fs in os.walk('.') if '.git' not in r for n in fs if n.endswith('.md')]
a=scan(LIVE,"VIVOS (9 ficheros tocados)")
b=scan(todos,"DIRECTORIO ENTERO")
print("ROJOS:", "0" if a==0 else a)
