"""Gate for `G1121-1`: explain a byte-delta between two licence bodies.

Pase 84 (`p1122`). The `p1121` left `4` bytes between two `GPL-3.0` bodies
unexplained and refused to assert a cause without measuring it. This gate
measures it, and ALSO encodes the trap the measurement exposed: the KB already
held a `4`-byte explanation for a DIFFERENT pair ("4 B de https"), and the
magnitude matches by arithmetic coincidence while the mechanism does not.

Rule enforced: a byte-delta is EXPLAINED only when a named, reversible
normalisation makes the two bodies byte-identical. A magnitude that merely
*matches* a count found elsewhere in the text is NOT an explanation.
"""

BOM = b"\xef\xbb\xbf"


def strip_bom(data: bytes) -> bytes:
    """Remove a leading UTF-8 BOM. Reversible and content-preserving."""
    return data[len(BOM):] if data.startswith(BOM) else data


def strip_trailing_blank_lines(data: bytes) -> bytes:
    """Collapse trailing blank lines to a single final newline."""
    if not data:
        return data
    stripped = data.rstrip(b"\n")
    return stripped + b"\n"


def normalise(data: bytes) -> bytes:
    return strip_trailing_blank_lines(strip_bom(data))


def word_count(data: bytes) -> int:
    """Words counted on the NORMALISED bytes, and the choice is NAMED.

    Counting on RAW bytes disagrees with `wc -w`, and the disagreement IS the
    BOM: `wc -w` in a UTF-8 locale treats `U+FEFF` (ZERO WIDTH NO-BREAK SPACE)
    as whitespace, while `bytes.split()` has no such notion and glues it to the
    first token. Same two files, two "word counts" -- the count is a property
    of the (file, operator) pair, not of the file. Measured `p1122`.
    """
    return len(normalise(data).split())


def raw_word_count(data: bytes) -> int:
    """Byte-level count, kept so the operator disagreement stays visible."""
    return len(data.split())


def explain_delta(a: bytes, b: bytes) -> dict:
    """Return a verdict dict. `explained` is True only on byte-equality."""
    na, nb = normalise(a), normalise(b)
    return {
        "raw_bytes": (len(a), len(b)),
        "raw_delta": abs(len(a) - len(b)),
        "bom": (a.startswith(BOM), b.startswith(BOM)),
        "crlf": (b"\r\n" in a, b"\r\n" in b),
        "words": (word_count(a), word_count(b)),
        "words_equal": word_count(a) == word_count(b),
        "raw_words": (raw_word_count(a), raw_word_count(b)),
        "raw_words_equal": raw_word_count(a) == raw_word_count(b),
        "normalised_equal": na == nb,
        "explained": na == nb,
    }


def magnitude_coincidence(data: bytes, token: bytes, delta: int) -> bool:
    """True when a token's occurrence count equals the byte-delta.

    This is the TRAP, not the explanation. `p1122` measured `4` occurrences of
    `https://` in both bodies against a `4`-byte delta caused by a BOM plus a
    newline. The function exists so the trap is detectable, never so it is
    treated as a cause.
    """
    return data.count(token) == delta
