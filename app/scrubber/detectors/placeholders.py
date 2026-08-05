class Placeholder:
    """
    Single source of truth for every redaction placeholder used across
    the project. If a placeholder name ever needs to change, it changes
    here only — nothing else in the codebase should hardcode these strings.
    """
    IBAN = "<IBAN>"
    PHONE = "<PHONE>"
    ACCOUNT_ID = "<ACCOUNT_ID>"
    CARD_NUMBER = "<CARD_NUMBER>"
    NATIONAL_ID = "<NATIONAL_ID>"
    EMAIL = "<EMAIL>"
    WALLET_ID = "<WALLET_ID>"
    ROUTING_ID = "<ROUTING_ID>"
    REFERENCE_ID = "<REFERENCE_ID>"
    ADDRESS = "<ADDRESS>"