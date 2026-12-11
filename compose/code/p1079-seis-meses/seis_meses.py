#!/usr/bin/env python3
"""p1079 - The unit mismatch: retention FLOORS are written in calendar months
and years; the engineering control is a CLOSED LIST OF WHOLE DAYS.

Art. 26(6) of Regulation (EU) 2024/1689 obliges the deployer of a high-risk AI
system to keep the automatically generated logs "for a period ... of at least
six months".  Moodle's standard log store expresses retention in whole days,
chosen from a closed select.  "Six months" is NOT a constant number of days, so
the only way to know whether an option satisfies the floor is to compute the
WORST CASE over every possible start date.

This script is stdlib-only, takes no credentials, makes NO network call, and
reads both inputs from the pinned snapshots beside it.

Controls are INSIDE each loop:
  POSITIVE  a span far above the floor must classify COMPLIANT
  NEGATIVE  a span of 2 days must classify SHORT
"""
import json, os, sys
from datetime import date
from calendar import monthrange

HERE = os.path.dirname(os.path.abspath(__file__))
YEARS = range(2026, 2032)


def plus_months(d, months):
    """Same day-of-month N months later, clamped to the target month's length."""
    m0 = d.month - 1 + months
    y = d.year + m0 // 12
    m = m0 % 12 + 1
    return date(y, m, min(d.day, monthrange(y, m)[1]))


def span_band(months):
    """(min, max, {span: example start date}) day-counts of N calendar months."""
    byspan = {}
    for y in YEARS:
        for mo in range(1, 13):
            for dy in range(1, monthrange(y, mo)[1] + 1):
                d = date(y, mo, dy)
                n = (plus_months(d, months) - d).days
                byspan.setdefault(n, d)
    return min(byspan), max(byspan), byspan


def classify(days, floor_max):
    if floor_max is None:
        return "UNSET"
    if days == 0:
        return "FOREVER"
    return "SHORT" if days < floor_max else "COMPLIANT"


def floor_months(spec):
    if spec is None:
        return None
    if "calendar_months" in spec:
        return spec["calendar_months"]
    return spec["calendar_years"] * 12


def main():
    snap = json.load(open(os.path.join(HERE, "snapshot_loglifetime.json")))
    floors = json.load(open(os.path.join(HERE, "snapshot_floors.json")))
    ladder = snap["ladder_days"]

    print("== THE LADDER UNDER MEASUREMENT ==")
    print("   %s  %s" % (snap["repo"], snap["path"]))
    print("   setting %s, default %r (%s)"
          % (snap["setting"], snap["default_value"], snap["default_meaning"]))
    print("   closed select: %s" % ", ".join(str(d) for d in ladder))
    print("   governs: %s" % snap["governs"])
    print()

    print("== STEP 1: HOW MANY DAYS IS A CALENDAR PERIOD, REALLY? ==")
    bands = {}
    for months, label in ((6, "six months"), (36, "three years")):
        lo, hi, byspan = span_band(months)
        bands[months] = (lo, hi)
        print("   %-12s -> %d to %d days  (%d distinct spans: %s)"
              % (label, lo, hi, len(byspan),
                 ", ".join("%d d e.g. %s" % (n, byspan[n].isoformat())
                           for n in sorted(byspan))))
        print("   %-12s    to satisfy it for EVERY log date you need >= %d days"
              % ("", hi))
    print()

    print("== STEP 2: EACH REGION'S FLOOR vs THE SAME TWELVE OPTIONS ==")
    verdicts = {}
    for region in ("EMEA", "North America", "APAC", "LATAM"):
        f = floors[region]
        months = floor_months(f["floor"])
        floor_max = bands[months][1] if months in bands else None
        if months is not None and months not in bands:
            lo, hi, _ = span_band(months)
            bands[months] = (lo, hi)
            floor_max = hi

        print("   --- %s" % region)
        print("       %s" % f["instrument"])
        if floor_max is None:
            print("       FLOOR: UNSET IN THE TEXT  (%s)" % f.get("note", ""))
        else:
            print("       FLOOR: %d calendar months  => >= %d days worst case"
                  % (months, floor_max))
        print("       applies from: %s" % (f["applies_from"] or "not yet law"))

        short = [d for d in ladder if classify(d, floor_max) == "SHORT"]
        ok = [d for d in ladder if classify(d, floor_max) == "COMPLIANT"]
        inband = ([d for d in ladder if bands[months][0] <= d <= bands[months][1]]
                  if floor_max else [])
        verdicts[region] = (floor_max, short, ok, inband)

        if floor_max is None:
            print("       verdict: NO option can be checked. Every option is")
            print("                compliant and none is, until the text fixes a period.")
        else:
            print("       options SHORT of the floor : %d of %d  %s"
                  % (len(short), len(ladder), short))
            print("       options that SATISFY it    : %d of %d  %s"
                  % (len(ok), len(ladder), ok))
            print("       options INSIDE the band    : %d  %s" % (len(inband), inband))
            print("       plus option 0 = never delete, which satisfies any floor")
            print("                       and collides with art. 5(1)(e) GDPR.")
        print()

    print("== CONTROLS (same code path as every verdict above) ==")
    emea_max = bands[6][1]
    pos, neg = classify(100000, emea_max), classify(2, emea_max)
    na_max = bands[36][1]
    pos2, neg2 = classify(100000, na_max), classify(2, na_max)
    uns = classify(365, None)
    rows = [("POSITIVE 100000 d vs 6 mo", pos, "COMPLIANT"),
            ("NEGATIVE      2 d vs 6 mo", neg, "SHORT"),
            ("POSITIVE 100000 d vs 3 yr", pos2, "COMPLIANT"),
            ("NEGATIVE      2 d vs 3 yr", neg2, "SHORT"),
            ("UNSET-FLOOR  365 d vs None", uns, "UNSET")]
    bad = 0
    for label, got, want in rows:
        ok = got == want
        bad += (not ok)
        print("   %-28s -> %-10s %s" % (label, got, "OK" if ok else "FAIL"))
    if bad:
        print("   CONTROL FAILED - nothing above is trustworthy")
        return 2
    print()

    print("== RESULT ==")
    e_max, e_short, e_ok, e_in = verdicts["EMEA"]
    n_max, n_short, n_ok, n_in = verdicts["North America"]
    print("   1. The six-month floor is %d-%d days, never a round 180."
          % (bands[6][0], bands[6][1]))
    print("      180 d is the option an admin READS as 'six months'. It is short")
    print("      by %d to %d days for EVERY possible start date."
          % (bands[6][0] - 180, bands[6][1] - 180))
    print("      Options inside the six-month band: %d." % len(e_in))
    print("   2. EMEA: %d of %d options break the floor; only %s satisfy it."
          % (len(e_short), len(ladder), e_ok))
    print("   3. North America is the STRICTER region, not the laxer one:")
    print("      a 3-year floor is %d-%d days, so even the ladder's largest"
          % (bands[36][0], bands[36][1]))
    print("      finite option (1000 d) is SHORT. Compliant finite options: %s."
          % (n_ok if n_ok else "NONE"))
    print("      In North America the ONLY compliant Moodle setting is 0 = never delete.")
    print("   4. APAC matches the EU NUMBER (6 months) on a DIFFERENT trigger,")
    print("      so the same %d-day setting serves both - by coincidence, not design."
          % bands[6][1])
    print("   5. LATAM mandates logging and fixes NO period, so conformance is")
    print("      unverifiable there by construction.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
