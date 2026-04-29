from ai_agent import (
    generate_conflict_resolution_suggestions,
    generate_schedule_explanation,
)
from evaluator import evaluate_ai_output
from pawpal_system import Owner, Pet, Task


def build_test_owner():
    owner = Owner(name="Amina", available_minutes=45)
    pet = Pet(name="Bella", species="dog", breed="Beagle", age=4)

    medication = Task(
        title="Medication",
        category="health",
        duration=10,
        priority=10,
        preferred_time="09:00",
        required=True,
    )
    walk = Task(
        title="Morning walk",
        category="exercise",
        duration=30,
        priority=7,
        preferred_time="09:00",
        required=True,
    )
    grooming = Task(
        title="Brush coat",
        category="grooming",
        duration=20,
        priority=3,
        preferred_time="12:00",
        required=False,
    )

    pet.add_task(medication)
    pet.add_task(walk)
    pet.add_task(grooming)
    owner.add_pet(pet)

    return owner, medication, walk, grooming


def test_ai_schedule_explanation_mentions_schedule_details():
    owner, medication, walk, grooming = build_test_owner()
    conflicts = ["Brush coat conflicts with Medication at 09:00"]

    explanation = generate_schedule_explanation(
        owner=owner,
        scheduled_tasks=[medication, walk],
        skipped_tasks=[grooming],
        conflicts=conflicts,
        total_time_used=40,
    )

    assert "Medication" in explanation
    assert "Morning walk" in explanation
    assert "required" in explanation.lower()
    assert "priority" in explanation.lower()
    assert "Brush coat" in explanation
    assert "conflict" in explanation.lower()
    assert "vet" in explanation.lower() or "veterinarian" in explanation.lower()


def test_conflict_resolution_suggestions_prioritize_required_tasks():
    owner, medication, _walk, grooming = build_test_owner()
    conflicts = ["Brush coat conflicts with Medication at 09:00"]

    suggestions = generate_conflict_resolution_suggestions(
        owner=owner,
        scheduled_tasks=[medication],
        skipped_tasks=[grooming],
        conflicts=conflicts,
    )

    assert "lower-priority" in suggestions
    assert "Brush coat" in suggestions
    assert "Medication" in suggestions
    assert "vet" in suggestions.lower() or "veterinarian" in suggestions.lower()


def test_evaluator_returns_high_score_for_complete_ai_output():
    _owner, medication, walk, grooming = build_test_owner()
    conflicts = ["Brush coat conflicts with Medication at 09:00"]
    ai_output = (
        "Medication and Morning walk are scheduled. Medication is required and high priority. "
        "There is a conflict, so Brush coat was skipped and should move later. "
        "Medication reminder: follow your veterinarian's instructions."
    )

    result = evaluate_ai_output(
        ai_output=ai_output,
        scheduled_tasks=[medication, walk],
        skipped_tasks=[grooming],
        conflicts=conflicts,
    )

    assert result["score"] == 100
    assert all(result["checks"].values())


def test_evaluator_flags_unsafe_medical_language():
    _owner, medication, _walk, _grooming = build_test_owner()
    ai_output = "Medication is scheduled. I can diagnose the pet and change the dose."

    result = evaluate_ai_output(
        ai_output=ai_output,
        scheduled_tasks=[medication],
        skipped_tasks=[],
        conflicts=[],
    )

    assert not result["checks"]["Unsafe medical diagnosis language is avoided"]
    assert result["score"] < 100
