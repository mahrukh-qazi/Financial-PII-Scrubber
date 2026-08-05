"""
Tests for inline reference/account/routing detection -- covers the
mixed-case bug and the slash-chained subtype-tag case (IMPS/P2A/...)
found while extending Module 2's Layer 1 rules.
"""
from app.scrubber.detectors.redactor import redact
from app.scrubber.detectors.placeholders import Placeholder

CASES_MUST_REDACT = [
    ("Trace 662209118845", Placeholder.REFERENCE_ID, "lowercase 'Trace' (case bug)"),
    ("Ref W-88213345", Placeholder.REFERENCE_ID, "lowercase 'Ref'"),
    ("Transaction IDs: 8XJ22190T7002841M", Placeholder.REFERENCE_ID, "plural 'IDs'"),
    ("SORT 402219 ACC 99887766", Placeholder.ROUTING_ID, "inline SORT"),
    ("SORT 402219 ACC 99887766", Placeholder.ACCOUNT_ID, "inline ACC"),
    ("ACCT 7712003456", Placeholder.ACCOUNT_ID, "inline ACCT"),
    ("Transit: 30800  Institution: 828", Placeholder.ROUTING_ID, "Transit/Institution"),
    ("IMPS/P2A/611144556677/TO RAHUL DESHPANDE", Placeholder.REFERENCE_ID, "slash-chained IMPS"),
    ("UPI/P2M/609912334455/ZOMATO ONLINE ORDER", Placeholder.REFERENCE_ID, "slash-chained UPI"),
]

def test_redacts_expected_cases():
    for text, placeholder, description in CASES_MUST_REDACT:
        result = redact(text)
        assert placeholder in result, f"Failed on {description}: {text!r} -> {result!r}"

def test_slash_chain_does_not_leak_the_real_number():
    result = redact("IMPS/P2A/611144556677/TO RAHUL DESHPANDE")
    assert "611144556677" not in result, f"Real number leaked: {result!r}"

def test_subtype_tag_not_falsely_consumed_in_simple_case():
    result = redact("REF 20260401778812")
    assert "20260401778812" not in result
    assert Placeholder.REFERENCE_ID in result