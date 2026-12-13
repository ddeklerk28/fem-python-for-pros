"""Week 2, Day 5: Comprehensions and integrated task processing.

Work through the sections in order. Predict the result before running each
part, then experiment with the supplied data and explain your choices.

Learning outcomes:
- Use list, dictionary, and set comprehensions appropriately.
- Use generator expressions for lazy, one-pass processing.
- Choose a regular loop when validation and exception handling are involved.
- Handle malformed input with specific exceptions.
- Combine the results into a small report and write it with a context manager.
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Sample data
# ---------------------------------------------------------------------------

tasks = [
    {"title": "Review tuples", "status": "DONE", "estimated_hours": 1},
    {"title": "Practice comprehensions", "status": "IN_PROGRESS", "estimated_hours": 2},
    {"title": "Build a report", "status": "TODO", "estimated_hours": 3},
    {"title": "Review decorators", "status": "DONE", "estimated_hours": 2},
]

# This second collection deliberately contains malformed records.
untrusted_tasks = [
    {"title": "Valid task", "status": "DONE", "estimated_hours": 2},
    {"title": "Missing estimate", "status": "TODO"},
    {"title": "Invalid estimate", "status": "DONE", "estimated_hours": "two"},
    {"title": "Another valid task", "status": "IN_PROGRESS", "estimated_hours": 3},
]

output_path = Path("task_collection_report.txt")


# ---------------------------------------------------------------------------
# Exercise 1 — Transform and filter with comprehensions
# ---------------------------------------------------------------------------
# Implement each function using the comprehension type requested.
#
# 1a. Return the titles of completed tasks in uppercase.
#     Expected values: ["REVIEW TUPLES", "REVIEW DECORATORS"]
#
# 1b. Return a dictionary mapping each task title to its status.
#
# 1c. Return a set containing the unique task statuses.
#
# 1d. In your own words, explain what happens if two tasks have the same
#     title in 1b. Explain why the set in 1c does not preserve an ordering.

def get_completed_titles(tasks):
    # TODO: Use a list comprehension.
    return [
        task['title'].upper()
        for task in tasks
        if task['status'] == "DONE"
    ]


def get_status_by_title(tasks):
    # TODO: Use a dictionary comprehension.
    return {
        task["title"]: task["status"]
        for task in tasks
    }


def get_unique_statuses(tasks):
    # TODO: Use a set comprehension.
    return {
        task['status']
        for task in tasks
    }


# ---------------------------------------------------------------------------
# Exercise 2 — Generator expressions and aggregation
# ---------------------------------------------------------------------------
# Create a generator expression that yields the estimated_hours for completed
# tasks, then use sum() to calculate the total.
#
# Requirements:
# - Do not build an intermediate list.
# - Only include tasks whose status is "DONE".
# - Experiment with calling next() before passing the generator to sum().
# - Explain why sum() then sees only the remaining values.
#
# Expected total with the sample data: 3

def calculate_completed_hours(tasks):
    # TODO: Create a generator expression and consume it with sum().
    return sum(
        task["estimated_hours"]
        for task in tasks
        if task["status"] == "DONE"
    )

# ---------------------------------------------------------------------------
# Exercise 3 — Validate untrusted task data
# ---------------------------------------------------------------------------
# Comprehensions are not the best fit here: each record needs validation and
# specific error handling. Use a regular for loop.
#
# Requirements:
# - Iterate through untrusted_tasks.
# - Read "title", "status", and "estimated_hours".
# - Convert estimated_hours to an integer.
# - Reject negative estimated hours by raising ValueError.
# - Catch KeyError for missing fields and ValueError for invalid numbers.
# - Print a useful message and continue processing the remaining records.
# - Return a new list containing only valid, normalized task dictionaries.
# - Do not catch Exception broadly.
#
# Expected valid titles: "Valid task", "Another valid task"

def validate_tasks(tasks):
    valid_tasks = []

    # TODO: Validate each task and append a normalized dictionary.
    # Keep exception handling close to the operation that can raise the error.
    for task in tasks:
        try:
            title = task["title"]
            status = task["status"]
            estimated_hours = task["estimated_hours"]

            if isinstance(estimated_hours, bool) or isinstance(estimated_hours, float):
                raise ValueError("Estimated hours must be a whole number")

            estimated_hours = int(estimated_hours)

            if estimated_hours < 0:
                raise ValueError("Estimated hours cannot be negative")

            valid_tasks.append({
                "title": title.strip().title(),
                "status": status,
                "estimated_hours": estimated_hours
            })

        except (KeyError, ValueError) as error:
            print(f"Invalid task: {error}")
            continue

    return valid_tasks

# ---------------------------------------------------------------------------
# Exercise 4 — Integrate the results into a report
# ---------------------------------------------------------------------------
# Implement build_report(tasks).
#
# Requirements:
# - Use the functions from Exercises 1 and 2.
# - Include completed task titles, unique statuses, and completed estimated
#   hours in the report.
# - Return a string; do not print from inside this function.
#
# Then implement write_report(filename, report):
# - Use a with statement to write the report to the file.
# - Do not close the file manually.
#
# Finally, build a report from the validated untrusted task data, write it,
# read it back using another with statement, and print the contents.

def build_report(tasks):
    # TODO: Combine the earlier functions into a readable report string.
    completed_task_titles = get_completed_titles(tasks)
    completed_hours = calculate_completed_hours(tasks)
    unique_statuses = get_unique_statuses(tasks)

    return (
        f"==== Task Report ====\n"
        f"Completed Tasks: {', '.join(completed_task_titles) or "No completed tasks"}\n"
        f"Completed Hours: {completed_hours or "0"}\n"
        f"Unique Statuses: {', '.join(sorted(unique_statuses)) or "No statuses available"}\n"
    )

ENCODING = 'utf-8'
def write_report(filename, report):
    # TODO: Write report to filename using a context manager.
    with open(filename, "w", encoding=ENCODING) as f:
        f.write(report)


def read_report(filename):
    # TODO: Read and return the report contents using a context manager.
    with open(filename, "r", encoding=ENCODING) as f:
        return f.read()


# ---------------------------------------------------------------------------
# Run your work
# ---------------------------------------------------------------------------
# Uncomment each section as you complete it. Predict the output first.

# print(get_completed_titles(tasks))
# print(get_status_by_title(tasks))
# print(get_unique_statuses(tasks))
# print(calculate_completed_hours(tasks))

valid_tasks = validate_tasks(untrusted_tasks)
report = build_report(valid_tasks)
write_report(output_path, report)
print(read_report(output_path))


# ---------------------------------------------------------------------------
# Reflection — explain your decisions
# ---------------------------------------------------------------------------
# 1. What makes a comprehension a good fit for Exercises 1a–1c?
# 2. Why is a regular loop clearer for Exercise 3?
# 3. What is the memory and evaluation difference between a list comprehension
#    and a generator expression?
# 4. Why does a generator not produce values it has already yielded?
# 5. What happens to the file if report generation or writing raises an error?
# 6. Which errors did you handle explicitly, and why did you choose those types?
