"""Week 3, Day 1: Type hints and modern annotations.

Implement each TODO yourself; do not look for a completed solution.
Follow the cycle: Predict -> Implement -> Run -> Break -> Explain -> Commit.

Learning outcomes:
- Annotate function parameters and return types, including unions (T | None).
- Annotate collections (list[...], dict[...], tuple[...]) without legacy typing imports.
- Define a type alias and annotate a higher-order function with Callable.
- Observe the difference between Python type annotations and runtime enforcement.
"""

from collections.abc import Callable, Iterable

# ---------------------------------------------------------------------------
# Sample data
# ---------------------------------------------------------------------------

tasks_by_id = {
    101: {"title": "Add type hints", "hours": 2, "done": True},
    102: {"title": "Run static type checker", "hours": 3, "done": False},
    103: {"title": "Model tasks with Pydantic", "hours": 4, "done": False},
}

# ---------------------------------------------------------------------------
# Exercise 1 — Type alias & basic function annotations
# ---------------------------------------------------------------------------
# Define a type alias `TaskData` for a single task dict (keys are str; values
# can be str, int, or bool).
#
# Then implement and fully annotate `get_task_title(tasks, task_id)`:
# - tasks: mapping from int task ID to TaskData
# - task_id: int
# - Returns the task's title (str) if found, or None if the ID does not exist.
# - Do NOT mutate tasks.
#
# TODO: Define TaskData and implement get_task_title with full type hints.

type TaskData = dict[str, str | int | bool]

def get_task_title(tasks: dict[int, TaskData], task_id: int) -> str | None:
    if task_id in tasks.keys():
        task = tasks[task_id]

        return task["title"]

    return None

get_task_title(tasks_by_id, 101)

# ---------------------------------------------------------------------------
# Exercise 2 — Tuple return & collection annotations
# ---------------------------------------------------------------------------
# Implement and fully annotate `summarize_hours(tasks)`:
# - tasks: iterable or list of TaskData
# - Returns a tuple of (total_hours, completed_hours), both ints.
# - Use a generator expression for at least one of the sums.
#
# TODO: Implement summarize_hours with full type hints.


def summarize_hours(tasks: Iterable[TaskData]) -> tuple[int, int]:
    total_hours = 0
    completed_hours = 0

    for task in tasks:
        if task["done"]:
            completed_hours += task["hours"]

        total_hours += task["hours"]

    return total_hours, completed_hours

test_tasks = tasks_by_id.values()
print(summarize_hours(test_tasks))

# ---------------------------------------------------------------------------
# Exercise 3 — Higher-order function with Callable
# ---------------------------------------------------------------------------
# Implement and fully annotate `filter_tasks(tasks, predicate)`:
# - tasks: list of TaskData
# - predicate: a Callable that takes a TaskData and returns a bool
# - Returns a new list[TaskData] containing only tasks where predicate(task)
#   is True.
#
# Test it by passing a small function (or lambda) that filters incomplete
# tasks (done == False).
#
# TODO: Implement filter_tasks with full type hints.


def filter_tasks(tasks: Iterable[TaskData], predicate: Callable[[TaskData], bool]) -> list[TaskData]:
    return [
        task
        for task in tasks
        if predicate(task)
    ]

filtered_tasks = filter_tasks(
    tasks_by_id.values(),
    lambda task: not task["done"]
)

print(filtered_tasks)
# ---------------------------------------------------------------------------
# Exercise 4 — Runtime vs. static reality check
# ---------------------------------------------------------------------------
# Predict first, then run:
# 1. Inspect `get_task_title.__annotations__` and print it.
# 2. Call `get_task_title(tasks_by_id, "101")` (passing a str instead of int).
#    Does Python raise a TypeError, or does it run normally? Why?
#
# TODO: Run your experiments below.
print(get_task_title.__annotations__)
print(get_task_title(tasks_by_id, "101"))

# ---------------------------------------------------------------------------
# Reflection — explain the mechanics
# ---------------------------------------------------------------------------
# 1. How do Python type hints differ from TypeScript types at runtime?
# 2. Why is `str | None` preferred over `Optional[str]` in Python 3.10+?
# 3. Why does `Callable[[TaskData], bool]` put the parameter types in a list?
