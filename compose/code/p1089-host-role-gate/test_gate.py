"""Pruebas de la puerta. Incluyen el caso que cazo el fallo de ESTE pase."""
import csv
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).parent


def test_gate_pasa_en_verde():
    r = subprocess.run([sys.executable, "-I", str(AQUI / "gate.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "cambian HACIA ARRIBA   : 7" in r.stdout


def test_la_refutacion_de_51_p2_se_publica():
    """`51-P2` pasa A6 y queda REFUTADA por A8; la puerta debe DECIR AMBAS COSAS.

    La primera version de este test exigia la frase de A6 y salio en ROJO al
    enmendar la puerta: la refutacion se habia mudado de aserto. **El caso se
    CONSERVA porque prueba que A6 sola no basta** — una taxonomia de 11 clases
    sobre 12 filas satisface «ningun rol > 50 %» por construccion.
    """
    r = subprocess.run([sys.executable, "-I", str(AQUI / "gate.py")], capture_output=True, text=True)
    assert "A6 (ningun rol > 50 %) : VERDE" in r.stdout
    assert "taxonomia DEGENERADA" in r.stdout
    assert "SEGUNDA MITAD de 51-P2 esta REFUTADA" in r.stdout
    assert "83.3 %" in r.stdout


def test_f2_una_ausencia_solo_vale_con_stderr_abierto():
    """El fallo de ESTE pase, conservado: `tr '/' '__'` mapea CARACTERES, no cadenas.

    El slug salia con UN subrayado, el fichero no existia, y `2>/dev/null` convertia
    el error en un resultado VACIO y limpio. Un vacio no es una ausencia si el canal
    de error esta cerrado.
    """
    import subprocess as sp
    slug = sp.run(["tr", "/", "__"], input="duenyo/repo", capture_output=True, text=True).stdout
    assert slug == "duenyo_repo", f"tr produjo {slug!r}"
    assert slug != "duenyo__repo", "tr NO duplica: es un mapeador de caracteres"

    with tempfile.TemporaryDirectory() as d:
        ausente = Path(d) / "duenyo__repo" / "config.py"
        # Con stderr CERRADO el grep devuelve vacio y parece 'no hay literal'.
        cerrado = sp.run(["grep", "-n", "host", str(ausente)], capture_output=True, text=True, )
        assert cerrado.stdout == ""
        # Con stderr ABIERTO dice la verdad: el fichero no existe.
        assert "No such file" in cerrado.stderr or "no existe" in cerrado.stderr


def test_poblacion_sin_marcador_como_dato():
    filas = list(csv.DictReader((AQUI / "roles.tsv").open(encoding="utf-8"), delimiter="\t"))
    assert filas, "TSV vacio"
    for f in filas:
        assert f["repo"].lower() not in ("repo", "nombre", "agente"), f
        assert "/" in f["repo"], f"fila sin owner/repo: {f['repo']}"
