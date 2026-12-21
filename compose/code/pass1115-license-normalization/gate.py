"""p1115 (pase 77) gate — license identity by NORMALIZED digest, not raw bytes.

Central claim under test: a RAW byte count does not identify a license. The
invariant is the digest of the text after removing the copyright notice
(as a SUBSTRING, never a whole line) and collapsing whitespace.

Also gates the market-figure arithmetic: an endpoint pair plus a CAGR is an
over-determined system, so a published CAGR can be checked against its own
published endpoints.
"""
import re, hashlib

COPYRIGHT = re.compile(r'Copyright\s*(\(c\)|\u00a9|\(C\))?\s*\[?\d{4}\]?([-,\u2013]\s*\d{4})?[^\n]*', re.I)
RESERVED = re.compile(r'All rights reserved\.?', re.I)


def normalize(text, terms_only=False):
    """Wrap-immune license normalizer.

    terms_only=True truncates at 'END OF TERMS AND CONDITIONS'. That is REQUIRED
    to compare Apache/GPL bodies, but it HIDES clauses appended after the
    marker -- which is exactly where real-world exceptions live. Callers that
    care about exceptions must pass terms_only=False.
    """
    if terms_only:
        i = text.find('END OF TERMS AND CONDITIONS')
        if i != -1:
            text = text[:i]
    text = COPYRIGHT.sub(' ', text)
    text = RESERVED.sub(' ', text)
    return re.sub(r'\s+', ' ', text).strip()


def digest(text, terms_only=False):
    return hashlib.sha256(normalize(text, terms_only).encode()).hexdigest()[:12]


def line_stripping_normalize(text):
    """The normalizer this KB used up to p1114. Kept ONLY as a negative control:
    it deletes whole LINES containing 'copyright', so on a wide-wrapped file it
    also deletes normative words that share that line. Never use it to decide."""
    kept = [l for l in text.split('\n') if 'copyright' not in l.lower()]
    return re.sub(r'\s+', ' ', '\n'.join(kept)).strip()


def implied_endpoint(start, cagr_pct, years):
    """Endpoint implied by a base value and a CAGR."""
    return start * (1 + cagr_pct / 100.0) ** years


def cagr_is_consistent(start, end, cagr_pct, years, tol=0.10):
    """True when a published CAGR reproduces its own published endpoints
    within `tol` relative error."""
    implied = implied_endpoint(start, cagr_pct, years)
    return abs(implied - end) / end <= tol, implied
