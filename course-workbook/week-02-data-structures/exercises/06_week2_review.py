"""Week 2 Cumulative Review — Question 6: Integrated Task Batch Processor.

Implement each TODO yourself; do not look for a completed solution.
Follow the cycle: Predict -> Implement -> Run -> Break -> Explain -> Commit.

Learning outcomes:
- Combine decorators, validation, exception propagation, data structures,
  and generators in a single workflow.
- Separate per-item validation (raising errors) from batch recovery (catching
  errors per record).
- Avoid mutating caller-owned dictionaries.
"""

from functools import wraps
import time

# ---------------------------------------------------------------------------
# Sample input data
# ---------------------------------------------------------------------------
# Includes valid tasks alongside edge cases: missing keys, blank title,
# boolean/float/negative hours, and a duplicate ID.

raw_tasks = [
    {"id": 101, "title": "  review python exceptions  ", "hours": 2},
    {"id": 102, "title": "Build decorator", "hours": 3},
    {"id": 103, "title": "Missing hours key"},
    {"id": 104, "title": "   ", "hours": 1},
    {"id": 105, "title": "Boolean hours trap", "hours": True},
    {"id": 106, "title": "Float hours trap", "hours": 2.5},
    {"id": 107, "title": "Negative hours", "hours": -1},
    {"id": 101, "title": "Duplicate ID task", "hours": 4},
]

# ---------------------------------------------------------------------------
# Part 1 — Timing decorator
# ---------------------------------------------------------------------------
# Implement timed(func).
#
# Requirements:
# - Use functools.wraps to preserve func's metadata (__name__, __doc__).
# - Accept arbitrary *args and **kwargs.
# - Measure elapsed time with time.perf_counter() in milliseconds.
# - Print the function name and elapsed time (even if func raises, or after
#   func completes—your choice, just be intentional and explain why).
# - Return the wrapped function's return value.
#
# TODO: Implement timed(func).


def timed(func):
    print(f"Decorating: {func.__name__}")

    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            delta_time = (time.perf_counter() - start_time) * 1000
            print(f"{func.__name__} executed for {delta_time:.2f}ms")

    return wrapper

@timed
def add(a, b):
    return a + b

# ---------------------------------------------------------------------------
# Part 2 — Single-task validation and normalization
# ---------------------------------------------------------------------------
# Implement normalize_task(raw_task: dict) -> dict.
#
# Requirements:
# - Validate:
#   - "id" is an int (and NOT a bool).
#   - "title" is a str and non-empty after .strip().
#   - "hours" is an int (and NOT a bool or float) and >= 0.
# - Do NOT catch KeyError or ValueError inside normalize_task—let them
#   propagate to the caller.
# - Do NOT mutate raw_task. Return a new dict:
#   {"id": ..., "title": <stripped title>, "hours": ...}
#
# TODO: Implement normalize_task(raw_task: dict) -> dict.

def is_int(val):
    return isinstance(val, int) and not isinstance(val, bool)

def normalize_task(raw_task: dict) -> dict:
    _id = raw_task["id"]
    if not is_int(_id):
        raise ValueError("id must be of type int")

    _title = raw_task["title"]
    if not isinstance(_title, str):
        raise ValueError("title must be of type string")

    _title = _title.strip()
    if not _title:
        raise ValueError("title may not be empty")

    _hours = raw_task["hours"]
    if not is_int(_hours):
        raise ValueError("estimated hours must be a whole number")

    if _hours < 0:
        raise ValueError("estimated hours cannot be negative")

    return {
        "id": _id,
        "title": _title,
        "hours": _hours
    }



# ---------------------------------------------------------------------------
# Part 3 — Batch processing with per-item error handling
# ---------------------------------------------------------------------------
# Implement process_batch(raw_tasks: list[dict]) -> tuple[dict[int, dict], list[str]].
#
# Requirements:
# - Decorate process_batch with @timed.
# - Validate each task independently using normalize_task(raw_task).
# - Catch (KeyError, ValueError) inside the loop so one bad task does not
#   abort the rest of the batch; append a descriptive error string to errors.
# - Store valid normalized tasks in valid_by_id keyed by task["id"].
# - If a duplicate task["id"] is already in valid_by_id, record an error in
#   errors instead of silently overwriting the existing task.
# - Return (valid_by_id, errors).
#
# TODO: Implement process_batch(raw_tasks: list[dict]).

def format_error(error):
    error_type = type(error).__name__
    base_error = f"Invalid task ({error_type}):"

    if isinstance(error, KeyError):
        return f"{base_error} key {error} is missing"

    return f"{base_error} {error}"

@timed
def process_batch(raw_tasks: list[dict]) -> tuple[dict[int, dict], list[str]]:
    valid_by_id = {}
    errors = []
    for raw_task in raw_tasks:
        try:
            valid_task = normalize_task(raw_task)
            valid_task_id = valid_task["id"]

            if valid_task_id in valid_by_id:
                raise ValueError(f"key of {valid_task_id} already exists")

            valid_by_id[valid_task_id] = valid_task
        except (ValueError, KeyError) as error:
            error_str = format_error(error)
            print(error_str)
            errors.append(error_str)
            continue

    return valid_by_id, errors

# ---------------------------------------------------------------------------
# Part 4 — Generator aggregation & verification
# ---------------------------------------------------------------------------
# Requirements:
# - Run process_batch(raw_tasks) and unpack (valid_by_id, errors).
# - Use a generator expression with sum() to calculate total_hours across
#   valid_by_id.values().
# - Print:
#   - valid_by_id
#   - errors
#   - total_hours
#   - process_batch.__name__ (to verify @wraps worked)
#
# TODO: Call process_batch, compute total_hours with a generator expression,
# and print the results.
(valid_by_id, errors) = process_batch(raw_tasks)

total_hours = sum(
    task["hours"]
    for task in valid_by_id.values()
)

print(valid_by_id)
print(errors)
print(total_hours)
print(process_batch.__name__)


# ---------------------------------------------------------------------------
# Reflection — explain the mechanics
# ---------------------------------------------------------------------------
# 1. Why did we check `not isinstance(value, bool)` before accepting an int?
# 2. If `normalize_task` mutated `raw_task` in place before raising an error,
#    what side effect would the caller see?
# 3. Why is `sum(... for task in valid_by_id.values())` preferred over
#    building an intermediate list first?
