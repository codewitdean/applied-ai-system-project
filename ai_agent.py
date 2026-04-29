"""AI-style schedule explanations for PawPal.

This module does not call an outside AI API. Instead, it uses the real
scheduler output to create clear, natural-language guidance that behaves like
an AI assistant while staying easy to test in a class project.
"""

from __future__ import annotations

from typing import Dict, List

from guardrails import add_medication_safety_reminder
from logger_config import get_logger
from pawpal_system import Owner, Task


logger = get_logger(__name__)


def _pet_name_for_task(owner: Owner, task: Task) -> str:
    """Find the pet that owns a task."""
    for pet in owner.pets:
        if task in pet.tasks:
            return pet.name
    return "Unknown pet"


def _format_task(task: Task, owner: Owner) -> str:
    """Create one readable task description."""
    pet_name = _pet_name_for_task(owner, task)
    required_text = "required" if task.required else "optional"
    return (
        f"{task.title} for {pet_name} at {task.preferred_time} "
        f"({task.duration} min, priority {task.priority}, {required_text})"
    )


def generate_schedule_explanation(
    owner: Owner,
    scheduled_tasks: List[Task],
    skipped_tasks: List[Task],
    conflicts: List[str],
    total_time_used: int,
) -> str:
    """Explain why the generated schedule makes sense."""
    logger.info("Generating AI schedule explanation")

    if not scheduled_tasks:
        explanation = (
            f"No tasks were scheduled for {owner.name}. The available time may be too short, "
            "or every task may have been completed, filtered out, or skipped."
        )
        return add_medication_safety_reminder(explanation, [task.title for task in skipped_tasks])

    task_lines = [_format_task(task, owner) for task in scheduled_tasks]
    priority_tasks = [task.title for task in scheduled_tasks if task.priority >= 8]
    required_tasks = [task.title for task in scheduled_tasks if task.required]

    explanation_parts = [
        f"PawPal scheduled {len(scheduled_tasks)} task(s) for {owner.name}, using {total_time_used} minute(s).",
        "Scheduled tasks: " + "; ".join(task_lines) + ".",
    ]

    if priority_tasks:
        explanation_parts.append(
            "Priority tasks are handled carefully: " + ", ".join(priority_tasks) + "."
        )
    else:
        explanation_parts.append("There are no high-priority tasks in this schedule.")

    if required_tasks:
        explanation_parts.append(
            "Required tasks are included so the most important care needs are not missed: "
            + ", ".join(required_tasks)
            + "."
        )
    else:
        explanation_parts.append("No required tasks were selected for this plan.")

    explanation_parts.append(
        "The order makes sense because tasks are shown by preferred time, while the scheduler "
        "also protects required and higher-priority care when conflicts happen."
    )

    if conflicts:
        explanation_parts.append(
            "Conflicts were found and should be reviewed: " + " ".join(conflicts)
        )

    if skipped_tasks:
        skipped_titles = ", ".join(task.title for task in skipped_tasks)
        explanation_parts.append(
            "Skipped tasks were left out because of time limits or conflicts: "
            + skipped_titles
            + "."
        )

    explanation = " ".join(explanation_parts)
    all_task_titles = [task.title for task in scheduled_tasks + skipped_tasks]
    return add_medication_safety_reminder(explanation, all_task_titles)


def generate_conflict_resolution_suggestions(
    owner: Owner,
    scheduled_tasks: List[Task],
    skipped_tasks: List[Task],
    conflicts: List[str],
) -> str:
    """Suggest realistic ways to fix conflicts and skipped tasks."""
    logger.info("Generating AI conflict resolution suggestions")

    suggestions: List[str] = []

    if conflicts:
        suggestions.append(
            "Review the conflicting time slots first. Keep required or medication tasks in place, "
            "then move the lower-priority task to a nearby open time."
        )
        suggestions.append("Conflicts noticed: " + " ".join(conflicts))

    if skipped_tasks:
        required_skipped = [task.title for task in skipped_tasks if task.required]
        optional_skipped = [task.title for task in skipped_tasks if not task.required]

        if required_skipped:
            suggestions.append(
                "Required skipped tasks need attention today: "
                + ", ".join(required_skipped)
                + ". Add more available minutes or move an optional task."
            )

        if optional_skipped:
            suggestions.append(
                "Optional skipped tasks can be rescheduled later: "
                + ", ".join(optional_skipped)
                + "."
            )

    if not conflicts and not skipped_tasks:
        suggestions.append(
            "No conflicts or skipped tasks need fixing. Keep the current plan and check tasks off as they are completed."
        )

    scheduled_medication = [
        task.title for task in scheduled_tasks if "medication" in task.title.lower()
    ]
    skipped_medication = [
        task.title for task in skipped_tasks if "medication" in task.title.lower()
    ]

    if scheduled_medication or skipped_medication:
        suggestions.append(
            "Medication tasks should stay near their intended time whenever possible."
        )

    output = " ".join(suggestions)
    all_task_titles = [task.title for task in scheduled_tasks + skipped_tasks]
    return add_medication_safety_reminder(output, all_task_titles)


def build_ai_schedule_report(
    owner: Owner,
    scheduled_tasks: List[Task],
    skipped_tasks: List[Task],
    conflicts: List[str],
    total_time_used: int,
) -> Dict[str, str]:
    """Return both AI sections used by the Streamlit app."""
    explanation = generate_schedule_explanation(
        owner=owner,
        scheduled_tasks=scheduled_tasks,
        skipped_tasks=skipped_tasks,
        conflicts=conflicts,
        total_time_used=total_time_used,
    )
    suggestions = generate_conflict_resolution_suggestions(
        owner=owner,
        scheduled_tasks=scheduled_tasks,
        skipped_tasks=skipped_tasks,
        conflicts=conflicts,
    )

    return {
        "explanation": explanation,
        "suggestions": suggestions,
        "combined_output": f"{explanation}\n\n{suggestions}",
    }
