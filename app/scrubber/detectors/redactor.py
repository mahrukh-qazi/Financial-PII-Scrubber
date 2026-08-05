from app.scrubber.detectors.patterns import PATTERN_RULES
from app.scrubber.detectors.keyword_rules import KEYWORD_RULES


def redact(text: str) -> str:
    """
    Apply both redaction layers to a block of text, in order.

    Layer 1 (shape-based) runs first: it removes anything with a
    recognizable structure regardless of context (IBANs, national IDs,
    emails, over-revealed card numbers, phone numbers).

    Layer 2 (keyword-anchored) runs second, on text that's already had
    shape-based PII removed: it catches PII with no safe universal shape
    (addresses, routing identifiers, reference IDs) by anchoring on the
    field label the source document provides, requiring 'Label: value'
    structure to avoid over-scrubbing free-text descriptions.
    """
    for rule in PATTERN_RULES:
        text = rule.apply(text)

    for pattern, placeholder in KEYWORD_RULES:
        text = pattern.sub(
            lambda m, ph=placeholder: f"{m.group('label')}: {ph}",
            text,
        )

    return text