"""Deadpan wallet persona, curated candidate drafts, and strict output validator."""

from __future__ import annotations

import random
import re

MAX_UTF8_BYTES = 200

_DOLLAR_AMOUNT_RE = re.compile(r"\$\d+(?:,\d{3})*(?:\.\d{2})?")
_LINE_BREAK_CHARS = ("\n", "\r", "\u0085", "\u2028", "\u2029")

BROKE_CLICHES: tuple[str, ...] = (
    "i'm broke",
    "im broke",
    "so broke",
    "dead broke",
    "flat broke",
    "broke again",
    "no money",
    "out of money",
    "empty wallet",
    "paycheck to paycheck",
    "ramen",
    "cobwebs",
    "moths",
    "dust",
    "zero dollars",
    "pennies",
    "crying in poor",
    "bank account is crying",
    "living on air",
    "sleep for dinner",
    "pocket lint",
)

CANDIDATE_DRAFTS: tuple[str, ...] = (
    'Bravo, Rockefeller! Rent, Wi-Fi, and that $49 2 AM "last pull" gacha charge plus a forgotten $15.99 trial left me guarding one expired gym pass and a spare house key.',
    'Slow clap, Warren Buffett! Car insurance, electric, and a $64.20 Target "just toothpaste" run left me holding three CVS receipts and a bent paperclip.',
    "Big spender alert! Student loans, groceries, and a $38.50 Uber Eats burrito at 11 PM demoted me to a leather folder for a punch card with two stamps.",
    "Thrilled for us! Gas, phone bill, and a $9.45 Starbucks oat latte plus a $29.99 forgotten cloud plan turned me into a vault for one loose Advil and a 2019 stub.",
    "Iconic budgeting! Rent, Trader Joe's, and a $42.80 impulse candle at midnight left me strictly babysitting an expired library card and a ketchup packet.",
)

DEFAULT_WINNING_LINE = CANDIDATE_DRAFTS[0]


class ValidationError(ValueError):
    """Raised when a wallet line violates bounty constraints."""


def validate_line(line: str) -> str:
    """Validate that a line is 1 line, <= 200 UTF-8 bytes, specific, and cliché-free."""
    if not isinstance(line, str):
        raise ValidationError("Line must be a string.")

    cleaned = line.strip()
    if not cleaned:
        raise ValidationError("Line must not be empty.")

    if any(ch in cleaned for ch in _LINE_BREAK_CHARS):
        raise ValidationError("Line must be a single line with no line breaks.")

    byte_len = len(cleaned.encode("utf-8"))
    if byte_len > MAX_UTF8_BYTES:
        raise ValidationError(
            f"Line exceeds {MAX_UTF8_BYTES} UTF-8 bytes (got {byte_len})."
        )

    lowered = cleaned.lower()
    for cliche in BROKE_CLICHES:
        if cliche in lowered:
            raise ValidationError(f"Line contains generic broke cliché: {cliche!r}.")

    if not _DOLLAR_AMOUNT_RE.search(cleaned):
        raise ValidationError("Line must include a specific dollar expense.")

    return cleaned


def generate_line(seed: int | None = None, index: int | None = None) -> str:
    """Return a validated wallet line (defaults to the winning draft)."""
    if index is not None:
        candidate = CANDIDATE_DRAFTS[index % len(CANDIDATE_DRAFTS)]
        return validate_line(candidate)

    if seed is not None:
        rng = random.Random(seed)
        candidates = list(CANDIDATE_DRAFTS)
        rng.shuffle(candidates)
        for candidate in candidates:
            try:
                return validate_line(candidate)
            except ValidationError:
                continue
        raise ValidationError("No valid candidate draft found.")

    return validate_line(DEFAULT_WINNING_LINE)
