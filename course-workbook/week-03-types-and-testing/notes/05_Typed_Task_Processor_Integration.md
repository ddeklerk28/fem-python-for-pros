# Typed Task Processor Integration

## Learning Outcomes

Combine type hints, static type checking, Pydantic models, and Pytest into a clean, end-to-end task batch processor that replaces Week 2's manual dictionary pipeline.

## Learn - 30 minutes

- Review Chapter 3's Exercise: Add Type Hints and Write Your First Test.
- Revisit your Week 2 `06_week2_review.py` implementation and identify what becomes simpler or safer with Pydantic and static typing.
- Plan the module boundary between domain models, batch processing logic, and tests.

## Practice - 30 minutes

Implement `05_typed_task_processor.py` with typed batch processing, Pydantic validation, per-item `ValidationError` collection, duplicate-ID handling, and generator-based hour totals, backed by Pytest tests and a clean static type check.

## Acceptance Criteria

- The processor runs cleanly from the terminal on a mixed batch of valid and invalid inputs.
- Static type checks pass with zero errors.
- Pytest passes across valid batches, invalid records, duplicate IDs, and empty-batch edge cases.
- You can explain the trade-offs between Week 2's manual dict validation and Week 3's typed Pydantic + Pytest approach.

## Scope Notes

Keep everything within Chapter 3's concepts. Avoid FastAPI routing, async endpoints, or database persistence; those begin in Chapter 4 and Chapter 5.
