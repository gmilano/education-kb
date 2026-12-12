"""Arnés del p1081. `python3 -I` quita el directorio del script de sys.path."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import p1081_census as M

P = F = 0
def ok(cond, label):
    global P, F
    if cond: P += 1
    else:
        F += 1
        print("FAIL: %s" % label)

def raises(exc, fn, label):
    global P, F
    try:
        fn()
    except exc:
        P += 1
        return
    except Exception as e:
        F += 1; print("FAIL(%s): esperaba %s, vino %r" % (label, exc.__name__, e)); return
    F += 1; print("FAIL(%s): no lanzó %s" % (label, exc.__name__))

# --- 1. el piso de la unidad: el §192 ---------------------------------------
ok(M.unidad_segura(184, "dias") is True,  "184 d cumple")
ok(M.unidad_segura(183, "dias") is False, "183 d NO cumple")
ok(M.unidad_segura(180, "dias") is False, "180 d NO cumple (el error que el pase existe para impedir)")
ok(M.unidad_segura(365, "dias") is True,  "365 d cumple")
ok(M.unidad_segura(6, "meses") is True,   "6 meses cumple")
ok(M.unidad_segura(5, "meses") is False,  "5 meses NO cumple")
ok(M.FLOOR_SAFE_DAYS == 184, "el piso seguro son 184 dias")
ok(M.FLOOR_NAIVE_DAYS == 180, "el piso ingenuo son 180 dias")
ok(M.FLOOR_SAFE_DAYS - M.FLOOR_NAIVE_DAYS == 4, "la brecha del §192 son 4 dias")

# --- 2. el censo: 15 plataformas --------------------------------------------
ok(len(M.CENSO) == 15, "el censo tiene 15 plataformas")
r = M.resumen()
ok(r["general"] == 2,  "2 con control general")
ok(r["estrecha"] == 4, "4 con control de clase estrecha")
ok(r["ninguno"] == 9,  "9 sin control alguno")
ok(sum(r.values()) == 15, "los tres cubos suman 15")

# --- 3. el veredicto por plataforma -----------------------------------------
sat = [p for p in M.CENSO if M.veredicto(p)[0]]
ok(sorted(sat) == ["Frappe framework", "Moodle"], "sólo Moodle y Frappe framework son satisfacibles")
ok(len(sat) == 2, "2 de 15 satisfacibles por configuración")
ok(M.veredicto("OpenEduCat")[1] == "NO EXISTE EL AJUSTE", "OpenEduCat: no existe el ajuste")
ok("art. 12" in M.veredicto("Gibbon")[1], "Gibbon: existe pero no es el art. 12")
ok("FECHA DE CORTE" in M.veredicto("Gibbon")[1], "Gibbon: el control es una fecha, no un plazo")
ok(M.veredicto("Fedena")[0] is False, "Fedena: no satisfacible")
ok(M.veredicto("Frappe framework")[0] is True, "Frappe framework: satisfacible")
ok(M.veredicto("Frappe LMS")[0] is False, "Frappe LMS (la app) NO, aunque el framework SÍ")

# --- 4. el hallazgo central: AMBOS satisfacibles están en DÍAS --------------
unidades = {M.CENSO[p]["unidad"] for p in sat}
ok(unidades == {"dias"}, "las 2 plataformas satisfacibles expresan el plazo en DIAS")
ok(all(not M.unidad_segura(180, M.CENSO[p]["unidad"]) for p in sat),
   "en las 2, el valor que se LEE como seis meses (180) incumple")

# --- 5. las 7 nuevas del pase 43 --------------------------------------------
nuevas = [p for p, e in M.CENSO.items() if e["pase"] == "p1081"]
ok(len(nuevas) == 7, "p1081 añade 7 plataformas")
sin = [p for p in nuevas if M.CENSO[p]["control"] != "general"]
ok(len(sin) == 6, "6 de las 7 nuevas no tienen control del art. 12 (P1081-2 predijo >= 5)")

# --- 6. licencia: API vs bytes ----------------------------------------------
ok(M.licencia_declarada_vs_fichero("frappe/frappe") == "CONCUERDA", "frappe/frappe concuerda")
ok(M.licencia_declarada_vs_fichero("GibbonEdu/core") == "CONCUERDA", "Gibbon concuerda")
ok("DISCREPA" in M.licencia_declarada_vs_fichero("claroline/Claroline"), "Claroline discrepa")
ok("DISCREPA" in M.licencia_declarada_vs_fichero("openeducat/openeducat_erp"), "OpenEduCat discrepa")
ok(len(M.discrepancias()) == 4, "4 de 7 discrepan (P1081-8)")
ok(M.AGPL3_CANON_BYTES == 34520, "AGPL-3 canónica = 34520 B")
ok(M.AGPL3_CANON_SHA12 == "57c8ff33c9c0", "AGPL-3 canónica sha12")
ok(M.LICENCIAS["claroline/Claroline"]["bytes"] - M.AGPL3_CANON_BYTES == 96,
   "Claroline = canónica + 96 B (93 B de título + 3 B de https)")
ok("INCOMPLETA" in M.LICENCIAS["openeducat/openeducat_erp"]["defecto"],
   "OpenEduCat: el fichero se autodesmiente")

# --- 7. vocabulario cerrado de región ---------------------------------------
for good in M.REGIONES:
    ok(M.check_region(good) == good, "region válida %s" % good)
ok(len(M.REGIONES) == 5, "5 regiones exactas")

# --- CONTROLES NEGATIVOS: cada uno con su diagnóstico propio ----------------
raises(M.UnitError,  lambda: M.unidad_segura(6, "semanas"),       "unidad semanas rechazada")
raises(M.UnitError,  lambda: M.unidad_segura(200, "horas"),       "unidad horas rechazada")
raises(M.ScopeError, lambda: M.veredicto("Blackboard"),           "plataforma fuera del censo")
raises(M.ScopeError, lambda: M.veredicto("Moodle Workplace"),     "variante no medida")
raises(M.LicenceError, lambda: M.licencia_declarada_vs_fichero("moodle/moodle"), "repo no medido")
for bad in ("Latam", "Brazil", "Europe", "latam", "LatAm", "Brasil", "Iberia"):
    raises(M.VocabError, (lambda b=bad: M.check_region(b)), "deriva de región %s" % bad)

print("==== PASS=%d  FAIL=%d ====" % (P, F))
sys.exit(1 if F else 0)
