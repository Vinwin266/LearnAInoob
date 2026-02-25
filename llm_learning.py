from __future__ import annotations

import re
from collections.abc import MutableMapping

SlotState = dict[str, str | None]

DEFAULT_SLOT_STATE: SlotState = {
    "city": None,
    "budget_max": None,
    "transmission": None,
    "fuel": None,
}

_AMOUNT = r"[$]?\d[\d,]*(?:\.\d+)?(?:\s*(?:k|l|lac|lakh|m|cr|crore))?"

_CITY_PATTERNS = [
    re.compile(
        r"\bcity\s+is\s+([a-z][a-z .'-]*?)(?=\s*[,.;]?\s*(?:budget|transmission|fuel|under|below)\b|$)",
        flags=re.IGNORECASE,
    ),
    re.compile(
        r"\bin\s+([a-z][a-z .'-]*?)(?=\s*[,.;]?\s*(?:under|below|budget|automatic|auto|manual|petrol|diesel|cng|ev|electric)\b|$)",
        flags=re.IGNORECASE,
    ),
]

_BUDGET_PATTERNS = [
    re.compile(rf"\bbudget(?:\s+max)?\s+is\s+({_AMOUNT})\b", flags=re.IGNORECASE),
    re.compile(rf"\bunder\s+({_AMOUNT})\b", flags=re.IGNORECASE),
    re.compile(rf"\bbelow\s+({_AMOUNT})\b", flags=re.IGNORECASE),
    re.compile(rf"\b({_AMOUNT})\s+budget\b", flags=re.IGNORECASE),
]

_TRANSMISSION_PATTERNS = [
    (re.compile(r"\b(?:automatic|auto)\b", flags=re.IGNORECASE), "automatic"),
    (re.compile(r"\bAT\b"), "automatic"),
    (re.compile(r"\bmanual\b", flags=re.IGNORECASE), "manual"),
    (re.compile(r"\bMT\b"), "manual"),
]

_FUEL_PATTERNS = [
    (re.compile(r"\bpetrol\b", flags=re.IGNORECASE), "petrol"),
    (re.compile(r"\bdiesel\b", flags=re.IGNORECASE), "diesel"),
    (re.compile(r"\bcng\b", flags=re.IGNORECASE), "cng"),
    (re.compile(r"\bev\b", flags=re.IGNORECASE), "electric"),
    (re.compile(r"\belectric\b", flags=re.IGNORECASE), "electric"),
]


def _extract_first_group(patterns: list[re.Pattern[str]], text: str) -> str | None:
    for pattern in patterns:
        match = pattern.search(text)
        if match:
            return match.group(1).strip().strip(".,!?;:")
    return None


def _extract_transmission(text: str) -> str | None:
    for pattern, normalized_value in _TRANSMISSION_PATTERNS:
        if pattern.search(text):
            return normalized_value

    explicit = re.search(r"\btransmission\s+is\s+([a-z]+)\b", text, flags=re.IGNORECASE)
    if explicit:
        return explicit.group(1).strip().lower()
    return None


def _extract_fuel(text: str) -> str | None:
    for pattern, normalized_value in _FUEL_PATTERNS:
        if pattern.search(text):
            return normalized_value

    explicit = re.search(r"\bfuel\s+is\s+([a-z]+)\b", text, flags=re.IGNORECASE)
    if explicit:
        return explicit.group(1).strip().lower()
    return None


def update_slot_state(slot_state: MutableMapping[str, str | None], text: str) -> MutableMapping[str, str | None]:
    """Update missing slots from user text."""
    if slot_state.get("city") is None:
        city = _extract_first_group(_CITY_PATTERNS, text)
        if city:
            slot_state["city"] = city

    if slot_state.get("budget_max") is None:
        budget = _extract_first_group(_BUDGET_PATTERNS, text)
        if budget:
            slot_state["budget_max"] = budget

    if slot_state.get("transmission") is None:
        transmission = _extract_transmission(text)
        if transmission:
            slot_state["transmission"] = transmission

    if slot_state.get("fuel") is None:
        fuel = _extract_fuel(text)
        if fuel:
            slot_state["fuel"] = fuel

    return slot_state


def update_slote_state(
    slot_state: MutableMapping[str, str | None],
    text: str,
) -> MutableMapping[str, str | None]:
    """Backward-compatible alias for the misspelled function name."""
    return update_slot_state(slot_state, text)
