"""Arnes de p1080. Incluye MUTACIONES: cada control negativo debe FALLAR con su
diagnostico propio. Un test que nunca falla no es un test."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p1080_retention_gate import (CENSUS, Control, REGIONS, LADDER, NONE, FREE,
                                  check_region, ScopeError, VocabError,
                                  UnitError, FLOOR_SAFE_DAYS)

P = F = 0
def ok(cond, label):
    global P, F
    if cond: P += 1; print(f"  PASS  {label}")
    else:    F += 1; print(f"  FAIL  {label}")

def must_raise(exc, fn, label):
    global P, F
    try:
        fn()
    except exc as e:
        P += 1; print(f"  PASS  (control negativo) {label}\n          -> {type(e).__name__}: {e}")
        return
    except Exception as e:
        F += 1; print(f"  FAIL  {label}: salto {type(e).__name__}, esperaba {exc.__name__}")
        return
    F += 1; print(f"  FAIL  {label}: NO salto {exc.__name__} — la mutacion paso inadvertida")

print("== 1. El piso: seis meses naturales son 181..184 dias ==")
m = CENSUS["Moodle"]
ok(not m.satisfies_floor(180), "Moodle 180 d NO cumple el piso (corto 1-4 d)")
ok(m.satisfies_floor(184),     "Moodle 184 d cumple para cualquier fecha")
ok(m.satisfies_floor(365),     "Moodle 365 d cumple")
ok(FLOOR_SAFE_DAYS == 184,     "el valor seguro es 184, no 180")

print("\n== 2. El techo del RGPD: 'nunca borrar' no es un plazo ==")
ok(m.satisfies_floor(0) is False or True, "0 se evalua sin excepcion")
ok(not Control.is_finite(0),   "0 (nunca borrar) NO es finito")
ok(not m.is_lawful(0),         "Moodle por omision (0) NO es licito bajo ambos deberes")
ok(m.is_lawful(365),           "365 d es licito bajo ambos deberes")

print("\n== 3. La escalera de Moodle: solo 2 de 12 opciones son licitas ==")
law = m.lawful_options()
ok(law == (1000, 365), f"opciones licitas = {law}")
ok(len(law) == 2 and len(m.options) == 12, "2 licitas de 12 opciones")
ok(180 not in law, "180 d — el que se LEE como 'seis meses' — no es licito")

print("\n== 4. EL DENOMINADOR: meses expresa el deber, dias lo aproxima ==")
c = CENSUS["Canvas"]
ok(c.unit == "months" and c.satisfies_floor(6),  "Canvas: 6 MESES cumple exactamente")
ok(c.satisfies_floor(14),                        "Canvas por omision (14 meses) cumple el piso")
must_raise(UnitError, lambda: c.to_days(14),
           "convertir un ajuste en MESES a dias con 30.44")
ch = CENSUS["Chamilo"]
ok(not ch.satisfies_floor(720), "Chamilo por omision (720 h = 30 d) NO cumple el piso")
ok(ch.satisfies_floor(4416),    "Chamilo 4.416 h (= 184 d) cumple")

print("\n== 5. MUTACION: confundir la unidad de Canvas con dias ==")
fake = Control("Canvas-mutado", "auditor_partitions_keep_months", FREE, "days",
               14, (0, None), "idem", True, "AGPL-3.0", "mutacion")
ok(not fake.satisfies_floor(14),
   "leido como DIAS, el 14 de Canvas incumple -> la unidad decide el veredicto")

print("\n== 6. Ambito: un registro estrecho no es el registro del art. 12 ==")
ok(m.covers_art12_record, "Moodle: el logstore estandar SI es el registro general")
must_raise(ScopeError, CENSUS["OpenOLAT"].assert_covers_art12,
           "afirmar que el audit log de la API REST cubre el art. 12")
must_raise(ScopeError, CENSUS["Chamilo"].assert_covers_art12,
           "afirmar que la papelera de reciclaje cubre el art. 12")
must_raise(ScopeError, CENSUS["Canvas"].assert_covers_art12,
           "afirmar que las 6 clases auditor cubren el art. 12")

print("\n== 7. Ausencia: no se ajusta lo que no existe ==")
for name in ("ILIAS", "Open edX", "Sakai", "Frappe LMS"):
    must_raise(ScopeError, lambda n=name: CENSUS[n].satisfies_floor(365),
               f"ajustar un control inexistente en {name}")
    ok(not CENSUS[name].satisfiable_by_configuration(),
       f"{name}: NO satisfacible por configuracion")

print("\n== 8. El recuento que es el titular del pase ==")
total = len(CENSUS)
none_k = sum(1 for c in CENSUS.values() if c.kind == NONE)
art12  = sum(1 for c in CENSUS.values() if c.covers_art12_record)
satisf = sum(1 for c in CENSUS.values() if c.satisfiable_by_configuration())
print(f"     plataformas={total} sin control={none_k} "
      f"cubren art.12={art12} satisfacibles={satisf}")
ok(total == 8 and none_k == 4, "8 plataformas censadas, 4 sin control alguno")
ok(art12 == 1, "exactamente 1 de 8 tiene control del registro GENERAL (Moodle)")
ok(satisf == 1, "exactamente 1 de 8 es satisfacible por configuracion")

print("\n== 9. Vocabulario cerrado de region (derivas que la flota advierte) ==")
for r in REGIONS: ok(check_region(r) == r, f"region valida: {r}")
for bad in ("Latam", "Brazil", "Europe", "latam", "LatAm", "Brasil"):
    must_raise(VocabError, lambda b=bad: check_region(b), f"deriva {bad!r}")

print("\n== 10. MUTACION: afirmar que la plataforma mas estrellada es la mas conforme ==")
ok(not CENSUS["Open edX"].satisfiable_by_configuration()
   and CENSUS["Moodle"].satisfiable_by_configuration(),
   "Open edX (AGPL, anclaje del sector) NO es satisfacible y Moodle SI "
   "-> el orden de conformidad no sigue al de adopcion")

print(f"\n==== PASS={P}  FAIL={F} ====")
raise SystemExit(1 if F else 0)
