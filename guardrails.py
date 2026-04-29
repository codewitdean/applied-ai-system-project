"""Simple safety guardrails for PawPal AI text.

These helpers keep the AI text focused on scheduling support instead of
medical diagnosis. They are intentionally small and beginner-friendly.
"""

from __future__ import annotations

from typing import Iterable


UNSAFE_MEDICAL_PHRASES = [
    "diagnose",
    "diagnosis",
    "cure",
    "stop medication",
    "change the dose",
    "increase the dose",
    "decrease the dose",
    "replace your vet",
    "instead of a vet",
]

MEDICATION_KEYWORDS = ["medication", "medicine", "pill", "dose", "prescription"]

SAFETY_REMINDER = (
    "Medication reminder: follow your veterinarian's instructions and contact a vet "
    "if anything seems unusual."
)


def contains_medication_task(task_titles: Iterable[str]) -> bool:
    """Return True when any task title looks medication-related."""
    for title in task_titles:
        lowered_title = title.lower()
        if any(keyword in lowered_title for keyword in MEDICATION_KEYWORDS):
            return True
    return False


def avoids_unsafe_medical_language(text: str) -> bool:
    """Return False if the text uses unsafe medical diagnosis language."""
    lowered_text = text.lower()
    return not any(phrase in lowered_text for phrase in UNSAFE_MEDICAL_PHRASES)


def add_medication_safety_reminder(text: str, task_titles: Iterable[str]) -> str:
    """Add a vet-safety reminder when medication tasks are present."""
    if not contains_medication_task(task_titles):
        return text

    if SAFETY_REMINDER.lower() in text.lower():
        return text

    return f"{text}\n\n{SAFETY_REMINDER}"
