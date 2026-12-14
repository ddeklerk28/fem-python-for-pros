# Type Hints and Modern Annotations

## Learning Outcomes

Annotate functions, collections, optional values, and callables clearly using modern Python type syntax, and explain why type hints do not enforce types at runtime.

## Learn - 30 minutes

- Watch the Type Hints lesson in Chapter 3.
- Compare Python's type annotations (`list[int]`, `dict[str, int]`, `str | None`, `Callable`) with TypeScript's type system.
- Investigate how type aliases work and where Python stores annotations (`__annotations__`).
- Observe what happens at runtime when a function receives an argument that violates its type hint.

## Practice - 30 minutes

Implement and annotate the task-lookup, hour-summarizing, and task-filtering functions in `01_task_type_hints.py`. Run the runtime vs. static experiment and record what you observe.

## Acceptance Criteria

- The exercise runs from the terminal.
- All function parameters, return types, and the `TaskData` type alias are annotated cleanly.
- You can explain how `Callable[[TaskData], bool]` describes a predicate function.
- You can explain why Python does not raise a `TypeError` when a mismatched type is passed to an annotated function.

## Scope Notes

Focus on Python's built-in annotation syntax and `collections.abc.Callable`. Do not introduce `mypy`, `pyright`, or Pydantic yet; those are covered in the next two sessions.
