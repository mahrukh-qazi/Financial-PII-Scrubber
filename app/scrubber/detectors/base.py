import re
from dataclasses import dataclass
from typing import Callable, Union


@dataclass
class PatternRule:
    """
    One Layer-1 (shape-based) redaction rule.

    replacement can be:
      - a plain string placeholder (most cases), or
      - a callable taking the regex Match and returning the replacement
        text (needed when the placeholder depends on what was matched,
        e.g. email vs wallet ID, or a masked-card cleanup).
    """
    name: str
    regex: re.Pattern
    replacement: Union[str, Callable[[re.Match], str]]

    def apply(self, text: str) -> str:
        return self.regex.sub(self.replacement, text)