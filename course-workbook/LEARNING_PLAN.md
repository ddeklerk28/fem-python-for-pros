# Python Learning Curriculum

## 1. Purpose

Develop a deep, practical understanding of Python by focusing on demonstrable engineering outcomes rather than memorizing syntax or rushing through course material.

The goal is to become proficient at reasoning about Python, solving problems independently, and making informed implementation decisions.

**Primary course:** [Master.dev — Pro Python](https://master.dev/courses/pro-python/)

**Curriculum:** [Python Fundamentals 1](https://python-pros.netlify.app/chapters/01-python-fundamentals-1/)

## 2. Learning Principles

1. **Outcome-based learning:** Every week has a tangible deliverable and measurable learning outcomes.
2. **Progressive complexity:** Each exercise builds on previously learned concepts.
3. **Depth over speed:** Progress depends on demonstrated understanding, not video completion.
4. **Independent practice:** Attempt exercises before consulting solutions.
5. **Conceptual understanding:** Explain why code behaves as it does, not merely how to write it.
6. **Scope discipline:** Exercises must use concepts introduced so far. Future concepts may be identified but should not be implemented prematurely.
7. **Practical evidence:** Every exercise produces working code that can be run, inspected, modified, and committed.
8. **Deliberate reflection:** Misconceptions, questions, and discoveries are recorded for future reference.

## 3. Weekly Schedule

**Monday–Friday: 1 hour per day**

- 30 minutes: Learn and investigate.
- 30 minutes: Implement and experiment.

The learning block includes watching relevant videos, investigating examples, predicting behavior, and recording questions.

The practice block focuses on independently implementing the day's outcome.

**Sunday: Weekly review and planning**

- Assess the week's learning outcomes.
- Identify misconceptions and remaining uncertainties.
- Test whether concepts can be applied to unfamiliar examples.
- Decide whether additional practice is necessary.
- Define the next week's objective and daily exercises.

Do not advance simply because a week has ended. Adjust the plan according to demonstrated understanding.

## 4. Standard Practice Cycle

Every exercise follows this cycle:

1. **Predict:** Explain what the code should do before running it.
2. **Implement:** Write the simplest solution using the concepts currently available.
3. **Run:** Execute the program and compare actual behavior with the prediction.
4. **Break:** Change inputs, explore edge cases, or investigate unexpected behavior.
5. **Explain:** Articulate the underlying mechanics and justify implementation decisions.
6. **Commit:** Save the completed outcome using an outcome-focused commit message.

## 5. Repository Conventions

Each week follows the same structure:

```text
course-workbook/
├── LEARNING_PLAN.md
└── week-NN-topic/
    ├── README.md
    ├── exercises/
    │   ├── 01_first_outcome.py
    │   ├── 02_second_outcome.py
    │   └── ...
    └── notes/
        ├── 01_First_Topic.md
        ├── 02_Second_Topic.md
        └── ...
```

### Responsibilities

- `LEARNING_PLAN.md`: Overall learning principles, curriculum progression, and current checkpoint.
- `README.md`: Weekly objective, outcomes, exercise sequence, acceptance criteria, definition of done, and weekly reflection.
- `exercises/`: Numbered Python implementations (`01_...py`–`05_...py`, plus optional review exercises) demonstrating individual outcomes.
- `notes/`: Numbered daily lesson guides (`01_Topic_Title.md`–`05_Topic_Title.md`), each following the same five sections:
  - `## Learning Outcomes`
  - `## Learn - 30 minutes`
  - `## Practice - 30 minutes`
  - `## Acceptance Criteria`
  - `## Scope Notes`

### Commit convention

Use descriptive, outcome-focused commit messages.

Example:

`week-01: add primitive task summary`

Exercise numbering represents the learning sequence, not difficulty.

## 6. Review Standards

Feedback should distinguish between three categories:

- **Required:** Necessary to meet the current exercise's stated outcome.
- **Observation:** A useful behavior, limitation, or edge case worth understanding.
- **Out of scope:** A concept or improvement that should wait until the relevant material has been introduced.

Do not introduce unnecessary abstractions, dependencies, or advanced techniques merely to polish an exercise.

Correctness matters, but so does the ability to explain the implementation independently.

## 7. Curriculum

### Week 01 — Python Overview

**Weekly outcome:** Build a runnable task status and deadline evaluator by progressively applying Python's fundamental language constructs.

| Day | Topic | Exercise |
|---|---|---|
| Monday | Variables, primitive values, expressions, f-strings | `01_primitive_task_summary.py` |
| Tuesday | Types, conversions, and imports | `02_task_deadline.py` |
| Wednesday | Enums and task status | `03_task_status.py` |
| Thursday | Functions, type hints, and conditionals | `04_task_evaluation.py` |
| Friday | Classes, dataclasses, and integration | `05_task_evaluator.py` |

### Week 02 — Data Structures and Collection Processing

**Weekly outcome:** Build a task collection processor that chooses suitable data structures, iterates and transforms collections, and handles expected errors explicitly.

| Day | Topic | Exercise |
|---|---|---|
| Monday | Tuples, sets, and dictionaries | `01_task_collections.py` |
| Tuesday | Looping through collections | `02_task_lookup.py` |
| Wednesday | Exceptions and error handling | `03_task_errors.py` |
| Thursday | Context managers and decorators | `04_resource_management.py` |
| Friday | Comprehensions and integrated collection processing | `05_task_collection_report.py` |

### Week 03 — Types, Pydantic, and Intro to Testing

**Weekly outcome:** Build a typed, Pydantic-validated task batch processor verified by a Pytest suite and passing static type checks.

| Day | Topic | Exercise |
|---|---|---|
| Monday | Type hints and modern annotations | `01_task_type_hints.py` |
| Tuesday | Static type checking (`mypy` / `pyright`) | `02_static_type_checking.py` |
| Wednesday | Data validation with Pydantic | `03_task_models.py` |
| Thursday | Introduction to Pytest | `04_test_task_validation.py` |
| Friday | Integration: typed, validated, tested task processor | `05_typed_task_processor.py` |

These are planned learning stages, not mandatory deadlines. The sequence can be adjusted based on the week's progress.

## 8. Progress Tracking

Maintain an explicit distinction between:

- **Planned:** The outcome has been defined.
- **In progress:** Learning or implementation is underway.
- **Completed:** A working implementation exists.
- **Demonstrated:** The outcome can be explained and applied independently.

Completion of an exercise does not automatically establish mastery.

## 9. Current Checkpoint

**Week 02 — Review completed**

Week 02's cumulative review (Questions 1–6, including `06_week2_review.py`) is complete. The next session is **Week 03, Day 01 — Type hints and modern annotations**.

Demonstrated understanding in Week 02:

- Selecting and combining lists, tuples, sets, and dictionaries with trade-offs in mind.
- Call-by-sharing: mutation vs. rebinding local parameters.
- Exception propagation across call stacks and per-item recovery inside batch loops.
- Generator-based context managers (`@contextmanager` + `try/finally`) and `@wraps` decorators.
- Lazy generator expressions vs. eager comprehensions.
- Boundary validation without mutating caller-owned dictionaries (including `bool` vs. `int` guards).

Important learning decision:

Keep each exercise within the concepts introduced so far. For example, do not introduce branching merely to improve singular/plural formatting during the primitive-values exercise.

## 10. Sunday Review Template

At the end of each week, answer:

1. What can I now implement independently?
2. Which concepts can I explain confidently?
3. Which misconceptions did I discover?
4. Where did my predictions differ from actual behavior?
5. What remains unclear?
6. Can I apply the concepts to an unfamiliar problem?
7. Should I advance, consolidate, or repeat an exercise?
8. What is the primary outcome for next week?
