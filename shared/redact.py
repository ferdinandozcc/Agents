"""
shared/redact.py
Personal data is masked before a trace line is written.

A trace records what each tool was asked to do, and a tool can be asked to do something with a person's
email, phone or bank account. The trace keeps the shape of the call and drops the value: the log shows
[EMAIL], never the email.

One rule per kind of field, in RULES. Order matters: an IBAN is tried before a phone number, so the digits
inside it are not read as one.

What this does not do. It masks the trace, not what the model reads: an agent that is asked to work on a
customer's email sees that email. Masking the input before the model reads it is a decision per use case
(it is done that way in contact-deflection-pilot, where the agent never needs the value). And a request
held for approval keeps its payload as it is, because the person approving has to see what would be sent.
"""
from __future__ import annotations

import re
from typing import Any


def _luhn(digits: str) -> bool:
    total, double = 0, False
    for ch in reversed(digits):
        d = int(ch) * (2 if double else 1)
        total += d - 9 if d > 9 else d
        double = not double
    return total % 10 == 0


def _card(m: re.Match[str]) -> str:
    digits = re.sub(r"\D", "", m.group(0))
    return "[CARD]" if 13 <= len(digits) <= 19 and _luhn(digits) else m.group(0)


RULES: list[tuple[str, re.Pattern[str], Any]] = [
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+"), "[EMAIL]"),
    ("iban", re.compile(r"\b[A-Z]{2}\d{2}(?:[ -]?[A-Z0-9]{4}){3,7}(?:[ -]?[A-Z0-9]{1,3})?\b"), "[IBAN]"),
    ("card", re.compile(r"(?<![\d.,])\d(?:[ -]?\d){12,18}(?![\d.,]\d)"), _card),
    ("national id", re.compile(r"\b(?:\d{8}[ -]?[A-HJ-NP-TV-Z]|[XYZ][ -]?\d{7}[ -]?[A-HJ-NP-TV-Z])\b"), "[ID]"),
    ("phone", re.compile(r"(?<![\w.,])(?:\+\d{1,3}[ .-]?)?(?:\(\d{2,4}\)[ .-]?)?[6-9]\d{2}[ .-]?\d{2,3}[ .-]?\d{2,3}(?:[ .-]?\d{2})?(?![\d.,]\d|\w)"), "[PHONE]"),
    ("phone", re.compile(r"(?<![\w.,])\+\d{1,3}[ .-]?\d(?:[ .-]?\d){7,12}(?!\w)"), "[PHONE]"),
]


def text(value: str) -> str:
    for _, pattern, mask in RULES:
        value = pattern.sub(mask, value)
    return value


def deep(value: Any) -> Any:
    """The same value with every string in it masked. Keys are left alone: they are field names."""
    if isinstance(value, str):
        return text(value)
    if isinstance(value, dict):
        return {k: deep(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [deep(v) for v in value]
    return value
