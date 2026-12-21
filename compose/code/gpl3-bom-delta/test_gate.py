import gate

CANON = b"                    GNU GENERAL PUBLIC LICENSE\nbody <https://a> <https://b> <https://c> <https://d>\n"
WITH_BOM = b"\xef\xbb\xbf" + CANON + b"\n"


def test_A1_bom_plus_newline_is_four_bytes():
    assert len(WITH_BOM) - len(CANON) == 4


def test_A2_delta_is_explained_by_named_normalisation():
    v = gate.explain_delta(WITH_BOM, CANON)
    assert v["raw_delta"] == 4
    assert v["explained"] is True
    assert v["normalised_equal"] is True


def test_A3_word_count_is_untouched_by_the_delta():
    v = gate.explain_delta(WITH_BOM, CANON)
    assert v["words_equal"] is True


def test_A4_bom_is_detected_on_one_side_only():
    v = gate.explain_delta(WITH_BOM, CANON)
    assert v["bom"] == (True, False)


def test_A5_no_crlf_involved():
    v = gate.explain_delta(WITH_BOM, CANON)
    assert v["crlf"] == (False, False)


def test_B1_magnitude_coincidence_is_real_and_is_NOT_a_cause():
    """The trap: 4 occurrences of `https://` against a 4-byte delta."""
    assert gate.magnitude_coincidence(CANON, b"https://", 4) is True
    # ...and yet the https count is identical on both sides, so it cannot
    # account for any delta at all.
    assert CANON.count(b"https://") == WITH_BOM.count(b"https://")


def test_B2_unexplained_delta_must_report_false():
    """A real content difference must NOT be reported as explained."""
    altered = CANON.replace(b"GENERAL", b"GENERALL")
    v = gate.explain_delta(altered, CANON)
    assert v["explained"] is False
    assert v["words_equal"] is True  # word count alone is NOT sufficient


def test_B3_word_equality_is_necessary_but_not_sufficient():
    altered = CANON.replace(b"GENERAL", b"GENERALL")
    v = gate.explain_delta(altered, CANON)
    assert v["words_equal"] is True and v["explained"] is False


def test_C1_raw_and_normalised_word_counts_DISAGREE_and_that_is_the_bom():
    """Kept deliberately: this assertion is what caught the gate's own bug.

    The first version of `word_count` counted RAW bytes and reported the two
    bodies as differing in words, contradicting `wc -w`, which calls them
    equal. Both are right about their own operator.
    """
    v = gate.explain_delta(WITH_BOM, CANON)
    assert v["words_equal"] is True
    assert v["raw_words_equal"] is False
    assert v["raw_words"][0] == v["raw_words"][1] + 1
