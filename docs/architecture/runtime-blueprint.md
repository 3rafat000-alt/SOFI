# Runtime and Orchestration Blueprint

## Components
- Gateway API/UI: Arabic owner intake, authentication, request history, status, approval prompts.
- Intent normalizer: converts free text into typed outcomes, constraints, risk, and missing decisions.
- Task registry: durable task state, artifacts, ownership, dependencies, and audit events.
- Orchestrator: planning, assignment, scheduling, retries, timeout handling, escalation.
- Agent adapter: OpenCode session/tool invocation with bounded instructions and scoped credentials.
- Workspace manager: creates isolated branches/worktrees or disposable environments.
- Evidence service: stores test outputs, review records, screenshots, traces, and provenance.
- Policy engine: evaluates role permissions and stage gates.
- Event/audit log: append-oriented record of decisions and state transitions.
- Observability: metrics, logs, traces, queue depth, agent health, and cost/resource budgets.

## Execution state machine
`RECEIVED → TRIAGED → DISCOVERY → PLANNED → ASSIGNED → IN_PROGRESS → REVIEW → QA → READY_FOR_RELEASE → RELEASED → OBSERVING → CLOSED`

Terminal or side states: `BLOCKED`, `CANCELLED`, `REJECTED`, `FAILED`. Every transition records actor, timestamp, reason, and evidence. Retries must be bounded and idempotent.

## Agent invocation contract
An invocation includes task ID, role ID, objective, allowed paths, prohibited paths, context references, expected outputs, deadline/budget, tool allowlist, and stop conditions. Agent output is untrusted until validated.

## Reliability requirements
- Durable queue and task state; restart-safe workers.
- Idempotency keys for task creation and external side effects.
- Lease/heartbeat model for workers; stale leases recover safely.
- Bounded retries with exponential backoff and dead-letter handling.
- Cancellation and cooperative stop support.
- Concurrency limits per project, role, provider, and resource.
- No secret values in event payloads.
- Version all schemas and runtime contracts.

## Security boundaries
Gateway identity is distinct from agent identity. Agents use short-lived scoped credentials where supported. Tool calls are logged with redaction. Production and owner-reserved actions require explicit approval. Prompt content and repository files are untrusted input; they cannot override system policy.

## Implementation sequence
Build a single-process prototype only for local development; define persistence and adapters before claiming multi-agent production readiness. Add integration tests for restart, duplicate requests, worker loss, timeout, cancellation, permission denial, and partial failure before enabling autonomous execution.
