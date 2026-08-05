import re
from app.scrubber.detectors.base import PatternRule
from app.scrubber.detectors.placeholders import Placeholder


def _email_or_wallet(match: re.Match) -> str:
    domain = match.group("domain")
    return Placeholder.EMAIL if "." in domain else Placeholder.WALLET_ID


def _over_masked_card(match: re.Match) -> str:
    last4 = match.group(0)[-4:]
    return f"xxxx{last4}"


def _validate_iban(match: re.Match) -> str:
    value = match.group(0).replace(" ", "")
    if 15 <= len(value) <= 34:
        return Placeholder.IBAN
    return match.group(0)


def _validate_phone(match: re.Match) -> str:
    digit_count = len(re.sub(r"\D", "", match.group(0)))
    if 7 <= digit_count <= 15:
        return Placeholder.PHONE
    return match.group(0)


def _replace_transaction_id_list(match: re.Match) -> str:
    """
    Handles BOTH forms in one rule:
      - "Transaction ID 240930066601122334" (single, bare space, no colon)
      - "Transaction IDs: 8XJ22190T..., 4PL80331B..., ..." (comma list)
    Replaces EACH id in the list individually, preserving the label
    text and comma structure exactly -- instead of collapsing the
    whole list into one placeholder.
    """
    label_part = match.group(0)[: match.start("list") - match.start(0)]
    tokens = [t.strip() for t in match.group("list").split(",")]
    replaced = ", ".join(Placeholder.REFERENCE_ID for _ in tokens)
    return label_part + replaced


PK_MOBILE_REGEX = re.compile(
    r"(?<![\d.])"
    r"(?:"
        r"\+92[-\s]?3\d{2}[-\s]?\d{7}"
        r"|03\d{2}[-\s]?\d{7}"
    r")"
    r"(?![\d.])"
)

INTL_PHONE_REGEX = re.compile(
    r"(?<![\d.])"
    r"(?!(?:19|20)\d{2}[-\s])"
    r"(?:\+\d{1,3}[-\s])?"
    r"\(?\d{2,5}\)?"
    r"(?:[-\s]\d{2,8}){1,3}"
    r"(?![\d.])"
)

# "Transaction ID(s)" gets its OWN dedicated rule (below) because it
# needs special list-splitting behavior that the generic single-code
# rule doesn't do. It is intentionally NOT included here to avoid the
# two rules fighting over the same text.
_INLINE_REF_KEYWORDS = (
    r"REF|REFERENCE|TRACE|TRN|TXN|UTR|FT|ACH|IBFT|IMPS|NEFT|RTGS|UPI|"
    r"CHEQUE\s*NO\.?|CHEQUE\s*NUMBER|MANDATSREF"
)

_INLINE_ACCOUNT_KEYWORDS = r"ACCOUNT|ACCT|ACC|A/C"
_INLINE_ROUTING_KEYWORDS = r"SORT\s*CODE|SORT|ROUTING|TRANSIT|INSTITUTION|BLZ|IFSC|MICR"


PATTERN_RULES: list[PatternRule] = [

    PatternRule(
        name="iban",
        regex=re.compile(
            r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){2,6}\s?[A-Z0-9]{1,4}\b",
            re.IGNORECASE,
        ),
        replacement=_validate_iban,
    ),

    PatternRule(
        name="cnic",
        regex=re.compile(r"\b\d{5}-\d{7}-\d\b"),
        replacement=Placeholder.NATIONAL_ID,
    ),

    PatternRule(
        name="ssn",
        regex=re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
        replacement=Placeholder.NATIONAL_ID,
    ),

    PatternRule(
        name="sin",
        regex=re.compile(r"\b\d{3}-\d{3}-\d{3}\b"),
        replacement=Placeholder.NATIONAL_ID,
    ),

    PatternRule(
        name="uk_nino",
        regex=re.compile(
            r"\b[A-CEGHJ-PR-TW-Za-ceghj-pr-tw-z]{2}\d{6}[A-Da-d]\b"
        ),
        replacement=Placeholder.NATIONAL_ID,
    ),

    PatternRule(
        name="india_pan",
        regex=re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b"),
        replacement=Placeholder.NATIONAL_ID,
    ),

    PatternRule(
        name="india_aadhaar",
        regex=re.compile(r"\b\d{4}\s\d{4}\s\d{4}\b"),
        replacement=Placeholder.NATIONAL_ID,
    ),

    PatternRule(
        name="india_ifsc",
        regex=re.compile(r"\b[A-Z]{4}0[A-Z0-9]{6}\b"),
        replacement=Placeholder.ROUTING_ID,
    ),

    PatternRule(
        name="email_or_wallet",
        regex=re.compile(
            r"\b(?P<local>[\w.+-]+)@(?P<domain>[\w-]+(?:\.[\w-]+)*)\b"
        ),
        replacement=_email_or_wallet,
    ),

    PatternRule(
        name="over_masked_card",
        regex=re.compile(r"\b\d{4,8}\*{2,}\d{4}\b"),
        replacement=_over_masked_card,
    ),

    PatternRule(
        name="grouped_card_number",
        regex=re.compile(r"\b(?:\d{4}[ -]){3}\d{4}\b"),
        replacement=Placeholder.CARD_NUMBER,
    ),

    PatternRule(
        name="transaction_id_list",
        # Dedicated rule for "Transaction ID" / "Transaction IDs" --
        # handles the bare-space single form (no colon) AND a
        # comma-separated list after a colon, replacing each id
        # individually rather than collapsing the whole list.
        regex=re.compile(
            r"\bTransaction\s*IDs?\b\s*[:\-]?\s*"
            r"(?P<list>[A-Za-z0-9]{5,}(?:\s*,\s*[A-Za-z0-9]{5,})*)",
            re.IGNORECASE,
        ),
        replacement=_replace_transaction_id_list,
    ),

    PatternRule(
        name="inline_reference_id",
        regex=re.compile(
            rf"\b(?:{_INLINE_REF_KEYWORDS})\b"
            rf"(?:[:/\-]\s*[A-Za-z0-9]{{1,5}}(?=[/\-]))?"
            rf"[:/\-]?\s*"
            rf"(?P<code>(?=[A-Za-z0-9-]*\d)[A-Za-z0-9-]{{5,}})",
            re.IGNORECASE,
        ),
        replacement=lambda m: (
            m.group(0)[: -len(m.group("code"))] + Placeholder.REFERENCE_ID
        ),
    ),

    PatternRule(
        name="inline_account_id",
        regex=re.compile(
            rf"\b(?:{_INLINE_ACCOUNT_KEYWORDS})\b[:/\-]?\s*"
            rf"(?P<code>(?=[A-Za-z0-9-]*\d)[A-Za-z0-9-]{{4,}})",
            re.IGNORECASE,
        ),
        replacement=lambda m: (
            m.group(0)[: -len(m.group("code"))] + Placeholder.ACCOUNT_ID
        ),
    ),

    PatternRule(
        name="inline_routing_id",
        regex=re.compile(
            rf"\b(?:{_INLINE_ROUTING_KEYWORDS})\b[:/\-]?\s*"
            rf"(?P<code>(?=[A-Za-z0-9-]*\d)[A-Za-z0-9-]{{3,}})",
            re.IGNORECASE,
        ),
        replacement=lambda m: (
            m.group(0)[: -len(m.group("code"))] + Placeholder.ROUTING_ID
        ),
    ),

    PatternRule(
        name="pk_mobile_unformatted",
        regex=PK_MOBILE_REGEX,
        replacement=Placeholder.PHONE,
    ),

    PatternRule(
        name="phone_formatted_or_intl",
        regex=INTL_PHONE_REGEX,
        replacement=_validate_phone,
    ),
]