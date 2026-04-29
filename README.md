# PawPal+ Responsible AI Pet Care Scheduler

## Original Project

My original Modules 1-3 project was **PawPal+**, a Streamlit app for helping pet owners organize daily care tasks. The original goal was to let users add pets, create tasks such as feeding, walks, grooming, and medication, then generate a schedule based on available time, preferred task times, priority, and required status. By Module 3, the system could sort tasks, detect simple time conflicts, skip tasks that did not fit, and explain the normal scheduler output.

## Title and Summary

**PawPal+ Responsible AI Pet Care Scheduler** helps busy pet owners build a daily care plan and understand why the plan was created. The app combines rule-based scheduling with AI-style explanations, conflict-resolution suggestions, safety guardrails, and reliability scoring.

This matters because AI systems should do more than generate confident-sounding text. PawPal+ shows how an AI feature can be paired with checks that evaluate whether the response is complete, useful, and safe for a real user.

## Features

- Add an owner with a daily available-time limit.
- Add pets with species, breed, and age.
- Add care tasks with title, category, duration, priority, preferred time, required status, and notes.
- Generate a normal PawPal schedule using the existing scheduler.
- Detect same-time scheduling conflicts.
- Track skipped tasks when the owner does not have enough available time.
- Generate an AI schedule explanation.
- Generate conflict-resolution suggestions.
- Score AI output from `0` to `100` using reliability checks.
- Add medication safety reminders and avoid unsafe medical diagnosis language.

## Architecture Overview

The system is organized around a simple object-oriented design.

- `Task` represents one pet care activity, such as medication, walking, feeding, or grooming.
- `Pet` stores pet information and a list of that pet's tasks.
- `Owner` stores the owner's name, available minutes, preferences, and pets.
- `Scheduler` builds the daily plan, sorts tasks, detects conflicts, stores selected tasks, stores skipped tasks, and tracks total time used.

The AI layer sits on top of the scheduler instead of replacing it.

- `ai_agent.py` reads the schedule results and creates natural-language explanations and suggestions.
- `evaluator.py` checks whether the AI output is reliable and returns a score.
- `guardrails.py` adds medication safety reminders and checks for unsafe medical language.
- `logger_config.py` provides simple logging for the AI modules.
- `app.py` connects everything in the Streamlit interface.

This design keeps the scheduling logic separate from the AI explanation logic. That makes the project easier to test, debug, and explain.

## System Diagram

The UML diagram shows the main relationship between `Owner`, `Pet`, `Task`, and `Scheduler`. An owner can have many pets, each pet can have many tasks, and the scheduler uses the owner's tasks to build a daily plan. The newer AI modules use the scheduler's output rather than changing the scheduler's core decision-making process.

![PawPal UML Diagram](diagrams/system_architecture.png)

## Setup Instructions

1. Clone the repository.

```bash
git clone https://github.com/codewitdean/applied-ai-system-project.git
cd applied-ai-system-project
```

2. Create and activate a virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Install dependencies.

```bash
pip install -r requirements.txt
```

4. Run the Streamlit app.

```bash
streamlit run app.py
```

5. Run the tests.

```bash
pytest -q
```

## Demo Links

- GitHub repository: https://github.com/codewitdean/applied-ai-system-project
- Loom walkthrough: https://www.loom.com/share/72d88d548e204e79a49602c2b31ab628
- Screenshot: [PawPal app screenshot](assets/pawpal_app_screenshot.png)

## Sample Interactions

### Example 1: Medication Conflict

**Inputs**

- Owner: `Amina`
- Available minutes: `45`
- Pet: `Bella`, dog, Beagle, age 4
- Task 1: `Medication`, health, 10 minutes, high priority, `09:00`, required
- Task 2: `Morning walk`, exercise, 30 minutes, high priority, `09:00`, required
- Task 3: `Brush coat`, grooming, 20 minutes, low priority, `12:00`, optional

**Resulting AI output**

The AI explanation mentions that PawPal scheduled the medication and walk, identifies both as important care tasks, and explains that the order follows preferred time while protecting required and high-priority care. The conflict suggestion recommends reviewing the `09:00` conflict, keeping medication close to its intended time, and moving the lower-priority task to a later opening. The reliability evaluator gives a high score because the output mentions scheduled tasks, conflicts, skipped tasks, and a medication safety reminder.

### Example 2: Optional Task Gets Skipped

**Inputs**

- Owner: `Jordan`
- Available minutes: `25`
- Pet: `Mochi`, cat, Mixed, age 2
- Task 1: `Breakfast feeding`, care, 10 minutes, high priority, `08:00`, required
- Task 2: `Play session`, care, 20 minutes, medium priority, `18:00`, optional
- Task 3: `Brush coat`, grooming, 15 minutes, low priority, `19:00`, optional

**Resulting AI output**

The AI explanation says that `Breakfast feeding` fits into the available time and is prioritized because it is required. It acknowledges that optional tasks may be skipped because the owner only has 25 minutes. The conflict-resolution section suggests rescheduling optional tasks later instead of removing required care.

### Example 3: No Conflicts

**Inputs**

- Owner: `Sam`
- Available minutes: `90`
- Pet: `Luna`, cat, Siamese, age 3
- Task 1: `Morning feeding`, care, 10 minutes, high priority, `08:00`, required
- Task 2: `Litter box clean`, care, 15 minutes, high priority, `10:00`, required
- Task 3: `Evening play`, exercise, 20 minutes, medium priority, `18:00`, optional

**Resulting AI output**

The AI explanation lists all scheduled tasks and explains that the order follows the preferred times. The conflict-resolution section says there are no conflicts or skipped tasks to fix. The reliability score remains strong because the output is complete and does not use unsafe medical language.

## Design Decisions

I kept the original scheduler as a rule-based system because the scheduling decisions should be predictable and easy to test. The AI layer explains and evaluates the schedule, but it does not secretly replace the scheduler's logic.

I used a deterministic AI-style agent instead of an external API. This trade-off means the text is less flexible than a large language model, but it is easier to run, does not require an API key, and produces consistent results for testing.

Conflict detection currently checks tasks with the exact same preferred time. This is simpler than modeling full time windows, but it catches obvious conflicts while keeping the project beginner-friendly.

The reliability evaluator uses clear checks instead of a vague quality score. This makes the score explainable: the user can see exactly which checks passed and which checks failed.

## Testing Summary

The automated tests cover both the original scheduler behavior and the new AI behavior.

Tested successfully:

- Marking a task complete.
- Adding tasks to a pet.
- Creating the next occurrence for recurring tasks.
- Generating AI schedule explanations.
- Suggesting conflict-resolution steps.
- Scoring complete AI output.
- Flagging unsafe medical diagnosis language.

One issue I found during testing was that the test runner did not automatically import project files from the root directory. I fixed that by adding `tests/conftest.py`, which adds the project root to the Python path during tests.

Another practical issue was that Streamlit's default port, `8501`, was already being used on my machine. Running the app on another port solved the problem and reminded me that real testing includes the local environment, not only the code.

Current test result:

```bash
7 passed
```

## Reflection

This project taught me that AI engineering is not only about generating answers. It is also about designing systems that are understandable, testable, and responsible. PawPal+ helped me practice separating core logic from AI output, adding guardrails around sensitive topics like medication, and using reliability checks to evaluate whether an AI response actually meets user needs.

The biggest problem-solving lesson was that AI output can sound helpful while still missing important details. Building the evaluator made me think more critically about how to measure quality, safety, and usefulness instead of trusting polished language.

## Portfolio Reflection

PawPal+ shows that I am an AI engineer who thinks beyond simply making a feature work. I built a system that combines traditional scheduling logic with AI-style explanations, conflict suggestions, guardrails, and reliability scoring. This project shows that I care about responsible AI, clear user experiences, and testable software.

## Loom Walkthrough Checklist

1. Open the Streamlit app.
2. Add an owner with limited available time.
3. Add a pet.
4. Add a required medication task.
5. Add another task at the same preferred time to create a conflict.
6. Add a lower-priority optional task that may be skipped.
7. Generate the schedule.
8. Show the normal PawPal schedule.
9. Show the AI schedule explanation.
10. Show the conflict-resolution suggestions.
11. Show the reliability score and checks.
12. End by explaining what you learned about responsible AI.
