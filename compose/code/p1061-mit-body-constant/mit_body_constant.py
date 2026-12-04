"""p1061 / P1061 -- the MIT body constant.

Closes the weakness `P1054` wrote against itself: a size BAND (1,062-1,093 B) over-fires
for a licensor with a long name and under-fires for a short one.  Subtract the copyright
line and the remaining MIT body is a CONSTANT, so the test becomes an equality.

Measured 2026-12-04 over 5 independent MIT grants (fixtures/):
    agrinho_site 1,061 B | agentic_star 1,068 | clerydata 1,073 | convive 1,079  -> body 1,037 B
    safespace    1,078 B                                                          -> body 1,036 B

All five are 21 lines.  `safespace` is the only deviation and the cause is exact: it has
NO FINAL NEWLINE, and that single absent `\n` is the whole 1-byte deficit.  Terms are
unaltered.  NOTE the trap this cost: `wc -l` counts newlines, so it reports 20 for
`safespace` and invites the wrong story (a dropped blank line).  Count lines, not newlines.

No network, no dependencies.  Verdicts are advisory about BYTES only -- `P1054`'s
restriction vocabulary still decides usability.
"""

BODY_BYTES = 1037      # MIT body with the copyright line removed
BODY_LINES = 21        # canonical MIT line count
COPYRIGHT_LINE_INDEX = 2   # 0-based: line 3 of a canonical MIT file

VERDICT_CANONICAL = "MIT-BODY:canonical"
VERDICT_NO_FINAL_LF = "MIT-BODY:no-final-newline"
VERDICT_OFF = "MIT-BODY:unexpected-size"
VERDICT_NOT_MIT = "NOT-MIT-SHAPED"


def _lines(data):
    return data.decode("utf-8", "replace").splitlines(True)


def copyright_line(data):
    """The copyright line, or None when the file is not MIT-shaped."""
    ls = _lines(data)
    if len(ls) <= COPYRIGHT_LINE_INDEX:
        return None
    cand = ls[COPYRIGHT_LINE_INDEX]
    return cand if cand.lower().lstrip().startswith("copyright") else None


def body_size(data):
    """Bytes remaining once the copyright line (and its newline) is deleted."""
    ls = _lines(data)
    if len(ls) <= COPYRIGHT_LINE_INDEX:
        return len(data)
    return len("".join(ls[:COPYRIGHT_LINE_INDEX] + ls[COPYRIGHT_LINE_INDEX + 1:]).encode("utf-8"))


def classify(data):
    """(verdict, body_bytes, n_lines).  Bytes only -- never a usability verdict."""
    if b"Permission is hereby granted, free of charge" not in data:
        return (VERDICT_NOT_MIT, body_size(data), len(_lines(data)))
    if copyright_line(data) is None:
        return (VERDICT_NOT_MIT, body_size(data), len(_lines(data)))
    n = len(_lines(data))
    b = body_size(data)
    if b == BODY_BYTES and n == BODY_LINES:
        return (VERDICT_CANONICAL, b, n)
    if b == BODY_BYTES - 1 and n == BODY_LINES and not data.endswith(b"\n"):
        return (VERDICT_NO_FINAL_LF, b, n)
    return (VERDICT_OFF, b, n)


def p1054_band_would_flag(total_bytes):
    """True when P1054's 1,062-1,093 B band misjudges a file this size."""
    return not (1062 <= total_bytes <= 1093)
