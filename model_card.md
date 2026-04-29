# PawPal+ Model Card and Responsible AI Reflection

## Project Name

**PawPal+ Responsible AI Pet Care Scheduler**

## Base Project

The base project is **PawPal+**, my Modules 1-3 pet care scheduling app. The original system let users add pets, create care tasks, generate a daily schedule, detect same-time conflicts, and show skipped tasks when the owner did not have enough available time.

## AI System Purpose

The AI layer helps explain the schedule in plain language, suggest realistic conflict fixes, and evaluate whether the AI output is reliable. It is designed to support scheduling decisions, not replace a veterinarian or make medical decisions.

## How The AI Works

This project uses a deterministic AI-style agent instead of an external language model API. The agent reads structured scheduler output, including scheduled tasks, skipped tasks, conflicts, required tasks, priorities, and total time used. It then creates natural-language explanations and conflict-resolution suggestions.

The evaluator scores the AI output from `0` to `100` using clear checks:

- AI output is not empty.
- Scheduled tasks are mentioned.
- Conflicts are acknowledged.
- Skipped tasks are acknowledged.
- Medication tasks include a safety reminder.
- Unsafe medical diagnosis language is avoided.

## Limitations and Biases

One limitation is that the AI only knows what the user enters. If a user marks the wrong task as high priority or forgets to mark medication as required, the system may produce a less useful schedule. The scheduler also detects conflicts only when tasks have the exact same preferred time, so it does not yet detect overlapping time windows.

The system may be biased toward tasks labeled as `required` or high priority because those values strongly influence scheduling and explanations. This is useful when the data is accurate, but it can reinforce user-input mistakes when the data is incomplete or wrong.

## Possible Misuse and Prevention

The system could be misused if someone treats it as veterinary advice. For example, a user might expect the AI to decide whether a pet needs medication, diagnose symptoms, or change a dosage.

To reduce this risk, the AI output includes guardrails. Medication-related tasks trigger a safety reminder telling users to follow veterinarian instructions. The evaluator also checks that unsafe medical diagnosis language is avoided. The app is intentionally framed as a scheduling assistant, not a medical expert.

## Testing Results

Testing showed that the core scheduling and AI features work as expected. The automated tests cover task completion, adding tasks to pets, recurring task creation, AI schedule explanations, conflict suggestions, reliability scoring, and unsafe medical language detection.

The current test suite passes:

```bash
7 passed
```

One issue discovered during testing was that pytest did not automatically import project modules from the root directory. I fixed this with `tests/conftest.py`. Another issue was that Streamlit port `8501` was already in use, so I ran the app on another available port during local testing.

## What Surprised Me While Testing Reliability

What surprised me most was that an AI response can sound helpful while still missing important details. For example, an explanation might mention scheduled tasks but forget skipped tasks, conflicts, or medication safety. That made the reliability evaluator feel important because it checks the actual content of the response instead of trusting polished language.

## AI Collaboration Reflection

I collaborated with AI during this project by using it for feature planning, code organization, testing ideas, and documentation. One helpful suggestion was to separate the AI work into `ai_agent.py`, `evaluator.py`, and `guardrails.py`. That made the system easier to understand, test, and explain.

One flawed or incomplete suggestion was assuming the app could run immediately on Streamlit's default port. In my environment, port `8501` was already being used, so I had to run the app on a different port. This reminded me that AI suggestions still need to be checked in the real development environment.

## Responsible AI Takeaway

This project taught me that responsible AI is not only about producing an answer. It is also about explaining how the answer was created, checking whether the answer is complete, and adding guardrails around sensitive topics. PawPal+ helped me practice building AI features that are useful, understandable, and safer for real users.
