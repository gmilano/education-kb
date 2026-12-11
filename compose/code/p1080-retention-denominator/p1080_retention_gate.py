"""p1080 — Puerta de conformidad de RETENCIÓN DE REGISTROS para plataformas educativas.

Mide si el deber de conservación del art. 26(6) del Reglamento (UE) 2024/1689
(>= 6 meses, en el responsable del despliegue) es SATISFACIBLE POR CONFIGURACION
en cada plataforma, y si el ajuste elegido respeta además el techo de limitacion
del plazo de conservacion del art. 5(1)(e) RGPD (la conservacion ha de ser FINITA).

Hallazgo que esta puerta codifica (`p1080`, pase 42): el obstaculo no es un valor
equivocado, es EL DENOMINADOR y, en 6 de 7 plataformas, la AUSENCIA del control.
Seis meses naturales son 181..184 dias segun la fecha de inicio, asi que un ajuste
denominado en DIAS solo es seguro para toda fecha si vale >= 184; uno denominado en
MESES expresa el deber de forma EXACTA por construccion.

Vocabulario de region CERRADO: exactamente las cinco cadenas de REGIONS.
"""

REGIONS = ("North America", "EMEA", "APAC", "LATAM", "Global")

# Seis meses naturales, en dias, segun fecha de inicio (medido en p1079).
FLOOR_MIN_DAYS = 181
FLOOR_SAFE_DAYS = 184  # seguro para CUALQUIER fecha de inicio

LADDER, FREE, NONE = "closed-ladder", "free-integer", "absent"


class ScopeError(ValueError):
    pass


class VocabError(ValueError):
    pass


class UnitError(ValueError):
    pass


def check_region(region):
    if region not in REGIONS:
        raise VocabError(
            f"region {region!r} fuera del vocabulario cerrado {REGIONS}"
        )
    return region


# --- Control de retencion, medido por bytes en p1080 -------------------------
class Control:
    def __init__(self, platform, setting, kind, unit, default, options,
                 scope, covers_art12_record, licence, evidence):
        self.platform = platform
        self.setting = setting
        self.kind = kind
        self.unit = unit                  # "days" | "hours" | "months" | None
        self.default = default
        self.options = options            # tuple para LADDER, (min,max) para FREE
        self.scope = scope
        self.covers_art12_record = covers_art12_record
        self.licence = licence
        self.evidence = evidence

    # --- conversion de unidades ---------------------------------------------
    def to_days(self, value):
        if self.unit == "days":
            return value
        if self.unit == "hours":
            return value / 24.0
        if self.unit == "months":
            # Un ajuste en MESES expresa meses naturales directamente; no se
            # convierte con 30.44. 6 meses son 6 meses para cualquier fecha.
            raise UnitError(
                "un ajuste denominado en MESES no se compara en dias: "
                "usa satisfies_floor(), que lo trata como exacto"
            )
        raise UnitError(f"unidad {self.unit!r} no convertible")

    # --- el piso del art. 26(6) ---------------------------------------------
    def satisfies_floor(self, value):
        """¿Este valor conserva >= 6 meses para CUALQUIER fecha de inicio?"""
        if self.kind == NONE:
            raise ScopeError(
                f"{self.platform}: no hay control de retencion que ajustar; "
                "el deber NO es satisfacible por configuracion"
            )
        if self.unit == "months":
            return value >= 6          # exacto por construccion
        if self.unit == "days":
            return value >= FLOOR_SAFE_DAYS
        if self.unit == "hours":
            return value >= FLOOR_SAFE_DAYS * 24
        raise UnitError(f"unidad {self.unit!r} desconocida")

    # --- el techo del art. 5(1)(e) RGPD -------------------------------------
    @staticmethod
    def is_finite(value):
        """0 (o negativo) significa NUNCA BORRAR en las tres plataformas que lo
        aceptan (Moodle, OpenOLAT). Nunca borrar no es un plazo."""
        return value > 0

    def is_lawful(self, value):
        """Lícito bajo AMBOS deberes: finito Y >= 6 meses."""
        return self.is_finite(value) and self.satisfies_floor(value)

    # --- ¿cubre el registro del art. 12? ------------------------------------
    def assert_covers_art12(self):
        if not self.covers_art12_record:
            raise ScopeError(
                f"{self.platform}: {self.setting!r} alcanza solo {self.scope!r}, "
                "que NO es el registro automatico de eventos del art. 12"
            )
        return True

    # --- conjunto licito de una escalera cerrada ----------------------------
    def lawful_options(self):
        if self.kind != LADDER:
            raise ScopeError(f"{self.platform}: no es escalera cerrada")
        return tuple(v for v in self.options if self.is_lawful(v))

    def satisfiable_by_configuration(self):
        if self.kind == NONE:
            return False
        if not self.covers_art12_record:
            return False
        if self.kind == LADDER:
            return len(self.lawful_options()) > 0
        return True  # entero libre: siempre se puede teclear un valor licito


# --- EL CENSO, medido por bytes el 2026-12-11 (p1080) -----------------------
CENSUS = {
 "Moodle": Control(
    "Moodle", "logstore_standard/loglifetime", LADDER, "days", 0,
    (0, 1000, 365, 180, 150, 120, 90, 60, 35, 10, 5, 2),
    "registro de actividad general (logstore estandar)", True, "GPL-3.0",
    "moodle/moodle@main public/admin/tool/log/store/standard/settings.php "
    "2.410 B sha256_12=ceb50bfba2f9"),
 "OpenOLAT": Control(
    "OpenOLAT", "restapi.auditlog.retention.days", FREE, "days", 365, (0, None),
    "registro de auditoria de la API REST unicamente", False, "Apache-2.0",
    "OpenOLAT/OpenOLAT@master src/main/java/org/olat/restapi/RestModule.java "
    "10.198 B sha256_12=f319b8d96dc0 (@Value ...:365)"),
 "Canvas": Control(
    "Canvas", "auditor_partitions_keep_months", FREE, "months", 14, (0, None),
    "seis clases auditor (AccountUser, Authentication, Course, GradeChange, "
    "FeatureFlag, Pseudonym)", False, "AGPL-3.0",
    "instructure/canvas-lms@master app/models/auditors/active_record/"
    "partitioner.rb 2.270 B sha256_12=a1d041922d0d"),
 "Chamilo": Control(
    "Chamilo", "recycle_bin_retention_hours", FREE, "hours", 720, (1, 87600),
    "papelera de reciclaje unicamente", False, "GPL-3.0",
    "chamilo/chamilo-lms@master src/CoreBundle/Settings/TrackingSettingsSchema"
    ".php 2.988 B sha256_12=005a597d1c99"),
 "ILIAS": Control(
    "ILIAS", None, NONE, None, None, None,
    "ninguno (solo retencion de objetos borrados en WebDAV)", False, "GPL-3.0",
    "ILIAS-eLearning@release_11: 8 vocabularios a 0 sobre repo indexable "
    "(ctl=12.432); unico acierto getDeletedObjectsRetentionPeriod() en WebDAV"),
 "Open edX": Control(
    "Open edX", None, NONE, None, None, None,
    "ninguno en la superficie de ajustes", False, "AGPL-3.0",
    "openedx/edx-platform@master lms/envs/common.py 135.851 B "
    "sha256_12=702173d07f71 + cms/envs/common.py 55.892 B "
    "sha256_12=6b5419a65d82: 0 aciertos de retencion/loglifetime/purge"),
 "Sakai": Control(
    "Sakai", None, NONE, None, None, None, "ninguno", False, "ECL-2.0",
    "sakaiproject/sakai@master default.sakai.properties 257.294 B "
    "sha256_12=07527c4bc18b: 0 aciertos de retencion"),
 "Frappe LMS": Control(
    "Frappe LMS", None, NONE, None, None, None, "ninguno", False, "AGPL-3.0",
    "frappe/lms@develop: 5 vocabularios a 0 sobre repo indexable (ctl=277)"),
}
