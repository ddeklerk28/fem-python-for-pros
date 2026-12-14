# Data Validation with Pydantic

## Learning Outcomes

Model and validate untrusted task data at application boundaries using Pydantic `BaseModel` and `Field` constraints, and handle `ValidationError` explicitly.

## Learn - 30 minutes

- Watch the Data Validation with Pydantic lesson in Chapter 3.
- Install Pydantic (`uv add pydantic`).
- Investigate how Pydantic differs from `@dataclass`: runtime parsing, coercion vs. strict validation, `Field` constraints, and custom validators.
- Compare Pydantic models with TypeScript + Zod schemas and with your manual `normalize_task()` from Week 2.

## Practice - 30 minutes

Replace Week 2's manual dictionary validation with a Pydantic `Task` model in `03_task_models.py`. Test it against valid dicts and edge cases (missing fields, blank titles, booleans/floats/negatives in `hours`) and inspect the structured `ValidationError` output.

## Acceptance Criteria

- Valid raw task dicts parse into typed `Task` instances with normalized fields.
- Invalid inputs raise `ValidationError` with clear field-level error details.
- You can explain when Pydantic coerces values vs. rejects them (including how strict mode affects `bool` and `float`).
- You can articulate why static type hints alone cannot validate untrusted input.

## Scope Notes

Focus on `BaseModel`, `Field`, validators, and `ValidationError`. Do not introduce FastAPI endpoints or database models yet.
