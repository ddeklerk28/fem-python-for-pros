# Introduction to Pytest

## Learning Outcomes

Write focused, repeatable unit tests with Pytest using plain `assert` statements, `pytest.raises`, and `@pytest.mark.parametrize` to verify both happy paths and failure cases.

## Learn - 30 minutes

- Watch the Introduction to Pytest lesson in Chapter 3.
- Install Pytest (`uv add --dev pytest`).
- Investigate test discovery rules (`test_*.py`, `def test_*`), assertion introspection, `pytest.raises`, and parametrized tests.
- Compare Pytest's plain `assert` style with Jest/Vitest `expect(...)` matchers.

## Practice - 30 minutes

Write a test suite in `04_test_task_validation.py` covering your Pydantic task model and task helper functions: valid normalization, whitespace stripping, invalid fields, negative hours, and duplicate-ID rejection.

## Acceptance Criteria

- `uv run pytest` discovers and runs all tests cleanly.
- Tests verify both expected return values and expected exceptions (`pytest.raises`).
- At least one group of edge cases uses `@pytest.mark.parametrize` to avoid copy-pasted test functions.
- You can deliberately break an implementation and read Pytest's failure diff to diagnose it.

## Scope Notes

Keep tests fast, isolated, and in-memory. Do not introduce database fixtures, mocking frameworks, or HTTP test clients yet.
