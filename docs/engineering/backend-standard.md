# Backend Engineering Standard

## Design
Use explicit domain boundaries, thin transport layers, validated inputs, typed application services, and persistence abstractions only where they add value. Keep business invariants close to the domain and enforce them transactionally.

## API
Document request/response schemas, authentication, authorization, idempotency, pagination, error semantics, rate limits, and compatibility. Generate client types from an authoritative OpenAPI contract where practical. Never expose internal exception details.

## Data integrity
Use database constraints as a second line of defense. Define transaction boundaries, locking/concurrency behavior, idempotency, consistency guarantees, and migration rollback strategy. For money, use integer minor units or exact decimal types; never binary floating point.

## Security
Validate and authorize every operation server-side. Prevent mass assignment, injection, insecure deserialization, SSRF, and object-level authorization gaps. Use safe password/session/token handling and secure headers.

## Testing
Unit-test domain rules; integration-test persistence, transactions, and external adapters; contract-test APIs; add concurrency and idempotency tests for critical flows. Use deterministic fake providers.

## Operations
Expose health/readiness, structured redacted logs, metrics, tracing where available, bounded timeouts, retries only for safe idempotent operations, and graceful shutdown.
