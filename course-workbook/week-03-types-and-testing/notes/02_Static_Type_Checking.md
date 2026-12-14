# Static Type Checking

## Learning Outcomes

Use a static type checker (`mypy` or `pyright`) to catch type mismatches, missing `None` checks, and incompatible collection operations before running Python code.

## Learn - 30 minutes

- Watch the Static Type Checking lesson in Chapter 3.
- Install a static type checker (`uv add --dev mypy` or configure `pyright`).
- Investigate how static type checkers handle union narrowing (`if value is None:`), `TypedDict`, and `Any`.
- Compare static type-checking errors in Python with TypeScript compiler (`tsc`) errors.

## Practice - 30 minutes

Build `02_static_type_checking.py` with typed task operations, deliberately introduce type errors (such as ignoring `None` or passing wrong collection types), observe the checker's diagnostics, and fix them cleanly using type narrowing rather than silencing errors.

## Acceptance Criteria

- The static type checker runs cleanly with zero errors on the final exercise file.
- You can explain at least two bugs caught statically that Python's runtime would have allowed or failed on later.
- You can narrow `T | None` safely without resorting to `# type: ignore`.

## Scope Notes

Keep the focus on static analysis of your own functions and data shapes. Do not introduce runtime validation libraries like Pydantic yet.
