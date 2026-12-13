# Week 02 — Data Structures and Collection Processing

## Objective

Understand how Python's built-in collections represent and organize related values, and how to process those collections clearly and safely.

The focus is on choosing an appropriate structure, understanding its behavior, and explaining the trade-offs — not memorizing methods.

## Weekly Outcome

Build a task collection processor that stores task information in suitable data structures, iterates and transforms collections, and handles expected errors explicitly.

By the end of the week, I should be able to implement and explain the solution independently, using the Data Structures section of the Pro Python course.

## Learning Resources

- [Pro Python — Course](https://master.dev/courses/pro-python/)
- [Python Fundamentals 1 — Curriculum](https://python-pros.netlify.app/chapters/01-python-fundamentals-1/)

## Daily Schedule

| Day | Focus | Exercise |
|---|---|---|
| Monday | Tuples, sets, and dictionaries | `01_task_collections.py` |
| Tuesday | Looping through collections | `02_task_lookup.py` |
| Wednesday | Exceptions and error handling | `03_task_errors.py` |
| Thursday | Context managers and decorators | `04_resource_management.py` |
| Friday | Comprehensions and integrated collection processing | `05_task_collection_report.py` |

Daily time allocation: 30 minutes learning and 30 minutes deliberate practice.

## Learning Outcomes

By the end of the week, I should be able to:

- [ ] Explain the differences between tuples, sets, dictionaries, and lists, and choose an appropriate structure for a problem.
- [ ] Describe collection ordering, uniqueness, mutability, and key lookup behavior.
- [ ] Iterate through collections and select the appropriate iteration pattern.
- [ ] Use comprehensions to transform or filter collections when they improve clarity.
- [ ] Explain how exceptions propagate and handle expected errors with specific exception types.
- [ ] Explain the purpose of context managers and the `with` statement.
- [ ] Explain what decorators do at a high level and identify their basic syntax.
- [ ] Integrate collection processing into a small, runnable task report.

## Exercise Requirements

Each exercise should:

1. Address a specific learning outcome.
2. Be implemented independently before consulting a solution.
3. Include experiments with alternative inputs or edge cases.
4. Produce observable behavior that can be verified.
5. Be explainable without relying on memorized syntax.

## Constraints

- Build on concepts from Week 01.
- Use only concepts introduced so far, unless an experiment explicitly calls for further investigation.
- Prefer the simplest implementation that satisfies the exercise.
- Avoid unnecessary dependencies and application scaffolding.
- Do not add abstractions simply to make the exercise look production-ready.
- Treat starter comments as prompts, not requirements to implement everything at once.

## Definition of Done

This week is complete when:

- [ ] All five exercises have working implementations.
- [ ] The weekly learning outcomes have been assessed honestly.
- [ ] Collection behavior and relevant edge cases have been explored.
- [ ] Expected invalid inputs are handled deliberately, without hiding unrelated errors.
- [ ] The final report can be explained and modified independently.
- [ ] The weekly review has been completed.

## Weekly Reflection

Complete this section during the weekly review.

### What I learned

- Monday (19/10/2026):
  - I understand the differences between list, tuple, set, and dict collections, and when to use each. 
  - Lists: ordered, mutable, allows duplicates, indexed by position.
  - Tuples: ordered, immutable, allows duplicates, indexed by position.
  - Sets: unordered, mutable, unique elements, no indexing.
  - Dictionaries: unordered, mutable, unique keys, key-value pairs, indexed by key.

- Tuesday (20/10/2026):
  - How to loop over different collection.
  - using .items() to unpack key-value pairs in dictionaries.
  - use enumeration for indexed looping

- Wednesday:
  - How to handle exceptions and errors in Python, including the use of try-except blocks and specific exception types.
  - How to raise exceptions deliberately to signal errors in code.
  - How to raise custom exceptions for specific error conditions.
- Thursday (21/10/2026):
  - How to use context managers and the `with` statement to manage resources.
  - How to create a simple context manager using a class with `__enter__` and `__exit__` methods.
  - How to create a simple context manager using a generator function with the `contextlib` module.
  - How to use decorators to modify the behavior of functions or methods.
  - How to create a simple decorator that logs function calls.
- Friday (22/10/2026):
  - How to use comprehensions to create new collections from existing ones.

### What I can now do independently

- Monday (19/10/2026): 
  - Define and use all four collection types, and explain their differences and use cases.

- Tuesday (20/10/2026):
  - Can loop over all collections, use conditions to filter items, and use basic comprehensions.
- Wednesday:
  - Can handle exceptions and errors in Python, including the use of try-except blocks and specific exception types.
- Thursday:
  - Work with context managers and decorators to manage resources and modify function behavior.
- Friday:
  - Create new collections using comprehensions, and explain the benefits of using comprehensions over traditional loops.
  - Explain when comprehensions are appropriate and when they may reduce clarity.

### What I still find difficult

- Tuesday (20/10/2026): 
  - Comprehensions will need some more practice to be able to use and read fluently
- Thursday (21/10/2026):
  - I forgot to return the function result in the wrapper function of the decorator, which caused the decorated function to return None instead of its expected result. I need to remember to return the result of the wrapped function in decorators.

### Questions to investigate

- Monday (19/10/2026): 
  - How Sets are actually useful since they are unordered and cannot be indexed.
- Tuesday (20/10/2026): 
  - What generator comprehensions are and how they work, and why they are useful. 
  - investigate the zip() function and how it works, and why it is useful.

### Changes for next week

-

### Next week's objective

-
