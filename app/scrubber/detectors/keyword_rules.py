import re
from app.scrubber.detectors.placeholders import Placeholder


def _make_rule(labels: list[str]) -> re.Pattern:
    label_alt = "|".join(labels)
    return re.compile(
        rf"(?i)\b(?P<label>{label_alt})\s*:\s*"
        rf"(?P<value>[^\n]+?)(?=\s{{2,}}|\||\n|$)"
    )


ADDRESS_RULE = _make_rule(
    [r"Customer\s*Address", r"Billing\s*Address", r"Address", r"Anschrift"]
)
ACCOUNT_ID_RULE = _make_rule(
    [r"A/?C\s*No\.?", r"Account\s*Number", r"Account\s*No\.?",
     r"Consumer\s*Number", r"Kontonummer"]
)
ROUTING_ID_RULE = _make_rule(
    [
        r"Sort\s*Code", r"Routing\s*Number", r"SWIFT(?:\s*Code)?", r"BIC",
        r"IFSC(?:\s*Code)?", r"Transit\s*Number", r"MICR", r"BLZ",
    ]
)
REFERENCE_ID_RULE = _make_rule(
    [r"Statement\s*Request\s*Ref\.?", r"Reference\s*(?:No\.?|ID)?",
     r"Trace\s*(?:No\.?|ID)?"]
)
NATIONAL_ID_RULE = _make_rule(
    [r"CNIC(?:\s*No\.?)?", r"SSN", r"SIN", r"PAN", r"Aadhaar", r"Steuer-ID"]
)

KEYWORD_RULES: list[tuple[re.Pattern, str]] = [
    (ADDRESS_RULE, Placeholder.ADDRESS),
    (ACCOUNT_ID_RULE, Placeholder.ACCOUNT_ID),
    (ROUTING_ID_RULE, Placeholder.ROUTING_ID),
    (REFERENCE_ID_RULE, Placeholder.REFERENCE_ID),
    (NATIONAL_ID_RULE, Placeholder.NATIONAL_ID),
]