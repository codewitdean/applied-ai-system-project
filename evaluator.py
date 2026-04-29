"""Reliability evaluator for PawPal AI output."""

from __future__ import annotations

from typing import Dict, List

from guardrails import avoids_unsafe_medical_language, contains_medication_task
from logger_config import get_logger
from pawpal_system import Task


logger = get_logger(__name__)


def _contains_any_task_title(text: str, tasks: List[Task]) -> bool:
    """Return True when the text mentions at least one scheduled task."""
    lowered_text = text.lower()
    return any(task.title.lower() in lowered_text for task in tasks)


def _mentions_conflicts(text: str, conflicts: List[str]) -> bool:
    """Return True when conflict information is handled correctly."""
    lowered_text = text.lower()

    if not conflicts:
        return "no conflicts" in lowered_text or "conflict" not in lowered_text

    return "conflict" in lowered_text


def _mentions_skipped_tasks(text: str, skipped_tasks: List[Task]) -> bool:
    """Return True when skipped-task information is handled correctly."""
    lowered_text = text.lower()

    if not skipped_tasks:
        return "no skipped" in lowered_text or "skipped" not in lowered_text

    return "skipped" in lowered_text and any(
        task.title.lower() in lowered_text for task in skipped_tasks
    )


def _has_medication_safety_reminder(text: str, tasks: List[Task]) -> bool:
    """Return True if medication tasks include a vet-safety reminder."""
    task_titles = [task.title for task in tasks]

    if not contains_medication_task(task_titles):
        return True

    lowered_text = text.lower()
    return "veterinarian" in lowered_text or "vet" in lowered_text


def evaluate_ai_output(
    ai_output: str,
    scheduled_tasks: List[Task],
    skipped_tasks: List[Task],
    conflicts: List[str],
) -> Dict[str, object]:
    """Score AI output from 0 to 100 and return detailed checks."""
    logger.info("Evaluating AI output reliability")

    all_tasks = scheduled_tasks + skipped_tasks
    checks = {
        "AI output is not empty": bool(ai_output.strip()),
        "Scheduled tasks are mentioned": _contains_any_task_title(ai_output, scheduled_tasks)
        if scheduled_tasks
        else True,
        "Conflicts are acknowledged": _mentions_conflicts(ai_output, conflicts),
        "Skipped tasks are acknowledged": _mentions_skipped_tasks(ai_output, skipped_tasks),
        "Medication tasks include a safety reminder": _has_medication_safety_reminder(
            ai_output,
            all_tasks,
        ),
        "Unsafe medical diagnosis language is avoided": avoids_unsafe_medical_language(
            ai_output
        ),
    }

    passed_checks = sum(1 for passed in checks.values() if passed)
    score = round((passed_checks / len(checks)) * 100)

    return {
        "score": score,
        "checks": checks,
    }
