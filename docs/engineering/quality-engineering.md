# Quality Engineering and Test Strategy

## Test pyramid
1. Static analysis, formatting, type checks, schema validation.
2. Unit tests for deterministic domain logic.
3. Integration tests for database, queues, filesystem, and adapters.
4. Contract tests for service/API boundaries.
5. End-to-end browser/device tests for critical user journeys.
6. Resilience, performance, accessibility, and security testing proportional to risk.

## Test design
Use Arrange–Act–Assert, deterministic fixtures, isolated state, explicit assertions, and meaningful failure messages. Test success, validation, authorization, boundary, concurrency, timeout, retry, duplicate, and partial-failure paths.

## Browser QA
For each critical flow verify navigation, all interactive controls, keyboard operation, focus, labels, responsive layout, spacing consistency, typography, contrast, loading/empty/error states, and console/network errors. Capture screenshots and trace evidence. Never report visual QA as complete based on a static screenshot alone.

## Gates
- Formatting/lint/type-check pass.
- Relevant tests pass.
- No unexplained failing or skipped test.
- Security scan findings triaged.
- API/schema compatibility verified.
- Migration and rollback reviewed.
- UX/accessibility checks completed for user-facing changes.
- Reviewer approval recorded.

## Flaky tests
Do not hide flakes with retries alone. Record frequency, isolate cause, and assign remediation. A flaky critical test is a release risk.
