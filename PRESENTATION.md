# PawPal+ Final Presentation

## 5-7 Minute Presentation Plan

### 1. Introduction

My project is PawPal+, a Streamlit app that helps pet owners organize daily care tasks. The final version adds responsible AI features that explain schedules, suggest conflict fixes, and score AI output for reliability.

### 2. Problem and Goal

Pet owners often need to balance feeding, walks, medication, grooming, and enrichment tasks. My goal was to build a system that creates a daily plan and helps users understand why that plan makes sense.

### 3. System Overview

The core classes are `Owner`, `Pet`, `Task`, and `Scheduler`. The scheduler builds the plan, detects conflicts, and tracks skipped tasks. The AI layer adds `ai_agent.py`, `evaluator.py`, and `guardrails.py` on top of that scheduler output.

### 4. Demo Flow

In the demo, I add an owner with limited available time, add a pet, add a medication task, add another task at the same time to create a conflict, and add an optional lower-priority task. After generating the schedule, I show the normal schedule, AI explanation, conflict suggestions, and reliability score.

### 5. Responsible AI Reflection

The main limitation is that the system depends on user input and does not understand pet health like a veterinarian. To prevent misuse, medication tasks include a safety reminder and the evaluator checks for unsafe diagnosis language.

### 6. What I Learned

I learned that AI systems should be evaluated, not just generated. A response can sound good while still missing important information, so reliability checks make the system more responsible and useful.

### 7. Links

- GitHub repository: https://github.com/codewitdean/applied-ai-system-project
- Loom walkthrough: https://www.loom.com/share/72d88d548e204e79a49602c2b31ab628
