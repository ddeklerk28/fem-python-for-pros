"""Week 2, Day 4: Context managers and decorators.

Work through the exercises in order. Implement each TODO yourself; do not look
for a completed solution. Run small experiments and explain the behavior in
your own words as you go.

Learning outcomes:
- Manage resources with the with statement.
- Implement a generator-based context manager with contextlib.contextmanager.
- Build a decorator that accepts arbitrary function arguments.
- Preserve a wrapped function's return value and metadata.
- Combine a context manager and decorator in a small task-report workflow.
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Exercise 1 — File resource management
# ---------------------------------------------------------------------------
# Implement write_tasks(filename, tasks).
#
# Requirements:
# - filename is a path (str or Path).
# - tasks is a list of dictionaries containing a "title" key.
# - Open the file in write mode using a with statement.
# - Write one task title per line.
# - Do not call file.close() manually.
#
# Then implement read_tasks(filename), which reads the file using a with
# statement and returns its lines as a list of strings (choose whether to
# remove trailing newline characters, and be consistent).
#
# Try the functions with the sample data below.

tasks = [
    {"title": "Learn context managers"},
    {"title": "Practice decorators"},
    {"title": "Review Python closures"},
]

output_path = Path("task_report.txt")

# TODO: Implement write_tasks(filename, tasks).
def write_tasks(filename, tasks):
    with open(filename, "w") as f:
        for task in tasks:
            f.write(f"{task['title']}\n")

# TODO: Implement read_tasks(filename).
def read_tasks(filename):
    try:
        with open(filename, "r") as f:
            content = f.read()
            return content

    except FileNotFoundError as not_found_error:
        print(f"[Error]: {not_found_error}")

# TODO: Write the sample tasks, read them back, and inspect the result.
# write_tasks(output_path, tasks)
# tasks = read_tasks(output_path)
# print(tasks)

# ---------------------------------------------------------------------------
# Exercise 2 — Build a timing context manager
# ---------------------------------------------------------------------------
# Implement timer(label) as a generator-based context manager.
#
# Requirements:
# - Use contextlib.contextmanager.
# - Use time.perf_counter() to measure elapsed time.
# - Print the label and elapsed time in milliseconds.
# - Report the elapsed time even if the with-block raises an exception.
#
# Experiment by timing a small piece of work. Then deliberately raise an
# exception inside the with-block and observe what happens.
#
# TODO: Import contextmanager from contextlib and time.
# TODO: Implement timer(label).

from contextlib import contextmanager
import time

@contextmanager
def timer(label: str):
    start = time.perf_counter()
    try:
        yield
    finally:
        elapsed_time = (time.perf_counter() - start) * 1000
        print(f"{label}: executed for {elapsed_time:.2f}ms")

with timer("long running loop"):
    total = 0
    for i in range(1_000_001):
        total += int(i)

    print(f"total: {total}")

# ---------------------------------------------------------------------------
# Exercise 3 — Build a reusable logging decorator
# ---------------------------------------------------------------------------
# Implement log_execution(func).
#
# Requirements:
# - The wrapper must accept arbitrary positional and keyword arguments.
# - Print a message before calling func.
# - Call func with the original arguments.
# - Print a message after the call.
# - Return the original function's result.
# - Use functools.wraps to preserve the wrapped function's metadata.
#
# Test it with a function that accepts both positional and keyword arguments
# and returns a value. Check __name__ and the returned value.
#
# TODO: Import wraps from functools.
# TODO: Implement log_execution(func)

from functools import wraps

def log_execution(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"executing: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"executed: {func.__name__}")
        return result

    return wrapper

@log_execution
def print_args(label, key1):
    return [label, key1]

print(print_args("cheese", key1="apple"))

# ---------------------------------------------------------------------------
# Exercise 4 — Integration: generate a task report
# ---------------------------------------------------------------------------
# Implement generate_task_report(tasks).
#
# Requirements:
# - Decorate it with @log_execution.
# - Use timer("generate task report") around the report-generation logic.
# - Produce a formatted report containing each task title.
# - Return the report string (printing it as well is optional).
# - Reuse your functions from the previous exercises where appropriate.
#
# Example call:
#
# generate_task_report(tasks)
#
# Think about which operation the decorator wraps and which operations the
# timer measures. They are related, but they are not the same mechanism.
#
# TODO: Implement generate_task_report(tasks).

@log_execution
def generate_task_report(tasks):
    with timer("generate task report"):
        report_str = "===== Tasks Report =====\n"
        for task in tasks:
            report_str += f"{task['title']}\n"

        return report_str

report = generate_task_report(tasks)
print(report)
# ---------------------------------------------------------------------------
# Reflection — explain the mechanics
# ---------------------------------------------------------------------------
# In your own words, answer these questions after completing the exercises:
#
# 1. When does a file opened with "with" get closed?
# 2. What does the contextmanager decorator do with a generator function?
# 3. What happens immediately before and after the yield in timer?
# 4. Why does wrapper need *args and **kwargs?
# 5. Why is functools.wraps useful?
# 6. In the integration exercise, what exactly is being timed?