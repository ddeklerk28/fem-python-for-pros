tasks = [
    {"title": "Learn Python", "completed": True},
    {"title": "Practice comprehensions", "completed": False},
    {"title": "Review decorators", "completed": True},
    {"title": "Build an application", "completed": False},
]

titles = [
    task["title"]
    for task in tasks
    if not task["completed"]
]

print(titles)

completed_tasks = {
    task["title"]: task["completed"]
    for task in tasks
    if task["completed"]
}

print(completed_tasks)

duplicate_tasks = [
    {"title": "Learn Python", "completed": True},
    {"title": "Learn Python", "completed": False},
    {"title": "Practice SQL", "completed": True},
    {"title": "Practice SQL", "completed": True},
]

unique_titles = {
    task["title"]
    for task in duplicate_tasks
}

print(unique_titles)

numbers = (x * x for x in range(5))

print(next(numbers))
print(next(numbers))
print(list(numbers))