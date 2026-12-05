# Part 1: Rewrite each for loop below as a list comprehension.
project_names = ["Payments API", "Developer Portal", "Ops Console"]

slugs = []
for name in project_names:
    slugs.append(name.lower().replace(" ", "-"))

slug = [name.lower().replace(" ", "-") for name in project_names]

print(slug)

tasks = [
    {"title": "ship docs", "done": False},
    {"title": "cut release", "done": True},
    {"title": "announce launch", "done": False},
]

open_titles = []
for task in tasks:
    if not task["done"]:
        open_titles.append(task["title"])

open_titles = [task["title"] for task in tasks if not task["done"]]
print(open_titles)


# Part 2: Write validate_project_name(name) that strips the input and
# raises ValueError("Project name cannot be blank.") if the result is empty. Otherwise it returns the cleaned name.
#
# Then call it with " " inside a try/except block and print the caught exception's message.
def validate_project_name(name: str):
    if not name:
        raise ValueError("Project name cannot be blank.")
    return name.strip().title()

try:
    cleaned_name = validate_project_name(" apPle ")
    print(cleaned_name)

except ValueError as value_error:
    print(value_error)


# Part 3: Define a Project dataclass with three fields:
#
# name: str
# slug: str
# archived: bool = False
# Create a Project instance, print it, and confirm archived defaults to False.
from dataclasses import dataclass

@dataclass
class Project:
    name: str
    slug: str
    archived: bool = False

project = Project("Payment API", "payment-api")
print(project)
