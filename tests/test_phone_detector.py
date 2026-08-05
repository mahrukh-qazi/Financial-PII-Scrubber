"""
Unit tests for the phone-number detection patterns.

These tests exist because phone numbers structurally resemble dates,
decimal amounts, and reference codes (all are "digits + separators").
Every negative test case below was a REAL false positive we hit while
building this scrubber against real statement data -- these tests lock
in those fixes so they can never silently regress.
"""

import pytest
from app.scrubber.detectors.patterns import PK_MOBILE_REGEX, INTL_PHONE_REGEX, _validate_phone
from app.scrubber.detectors.placeholders import Placeholder


def contains_phone_match(text: str) -> bool:
    """
    Mirrors the REAL pipeline behavior: PK mobile is a direct substitution,
    but the international pattern always goes through _validate_phone,
    which rejects short/implausible digit counts. Testing raw .search()
    without this step gives false positives that don't reflect actual
    scrubber output (confirmed against full-dataset runs).
    """
    result = PK_MOBILE_REGEX.sub(Placeholder.PHONE, text)
    result = INTL_PHONE_REGEX.sub(_validate_phone, result)
    return Placeholder.PHONE in result


# ------------------------------------------------------------------
# POSITIVE CASES
# ------------------------------------------------------------------

VALID_PHONES = [
    "0300-1234567",
    "0333-1234567",
    "03001234567",
    "03151234567",
    "0300 1234567",
    "+92-300-1234567",
    "+92 300 1234567",
    "+44 7700 900123",
    "07700 900123",
    "+91 98220 43210",
    "(0315) 1234567",
    "+49 151 98765432",  # German mobile, 8-digit final group
]

@pytest.mark.parametrize("text", VALID_PHONES)
def test_detects_valid_phone_numbers(text):
    assert contains_phone_match(text), f"Should have matched a phone in: {text!r}"


# ------------------------------------------------------------------
# NEGATIVE CASES
# ------------------------------------------------------------------

NON_PHONE_VALUES = [
    ("01 Apr 2026", "written date"),
    ("04/01/2026", "slash date"),
    ("2026-04-01", "ISO date"),
    ("2026-04-01 08:55:12", "ISO timestamp"),

    # Decimal values ('.' should NOT be treated as a phone separator)
    ("742.99", "decimal amount"),
    ("8,450.50", "comma formatted amount"),
    ("-1240.50 7210.00", "adjacent amount and balance"),
    ("PKR1,111.02Dr", "currency amount"),
    ("EUR178,953.67", "euro-style amount"),

    # Reference IDs
    ("20260401778812", "long reference number"),
    ("SR-20260501-000341", "statement reference"),
    ("GFP-2026-0412", "invoice reference"),
    ("NG-PAY-0401", "transaction reference"),
    ("Transaction ID 240930066601122334", "transaction id"),
    ("Trace 662209118845", "trace id"),
    ("REF 20260401778812", "reference id"),

    # IP address
    ("39.51.202.114", "IP address"),

    # Banking identifiers
    ("PK36SCBL00000011234567", "IBAN"),

    # Masked card
    ("Card xxxx2070", "masked card"),

    # Fee reference
    ("FEE-APR26", "fee reference"),

    # Year-prefixed values
    ("2025-04-01", "year-prefixed date"),
    ("2026-12-31", "year-prefixed date"),
    ("GFP-2026-0412", "year-prefixed invoice"),

    # German unlabeled digit strings (Layer 2 / keyword concern, not phone-shape)
    ("532013000", "German unlabeled account number, no separators"),
    ("37040044", "German BLZ bank code, no separators"),
]

@pytest.mark.parametrize("text,description", NON_PHONE_VALUES)
def test_does_not_match_non_phone_values(text, description):
    assert not contains_phone_match(text), (
        f"False positive: matched a phone inside {description}: {text!r}"
    )


def test_cnic_is_safe_only_within_full_pipeline_order():
    """
    In isolation, the phone validator CAN accept a 12-digit fragment of
    a CNIC shape. This is safe in practice ONLY because CNIC's own
    pattern runs earlier in PATTERN_RULES and redacts it first -- by
    the time phone detection runs, no raw CNIC text remains to match.
    This test documents that dependency explicitly rather than treating
    isolated-phone-regex safety as an implicit, unverified assumption.
    """
    from app.scrubber.detectors.redactor import redact
    result = redact("CNIC: 42201-7654321-3")
    assert Placeholder.NATIONAL_ID in result
    assert "42201-7654321-3" not in result