# Authority, Approvals, and Escalation

## Reserved decisions
Owner approval is required for production release/deployment, budget or paid-service commitment, external account changes, legal/compliance commitments, irreversible data operations, material business-rule changes, and exceptions that weaken security or quality controls.

## Stop conditions
Stop and escalate on: suspected secret exposure; data corruption; unclear ownership; destructive migration without recovery; production access uncertainty; conflicting instructions; unbounded cost; security boundary violation; inability to verify acceptance criteria.

## Escalation packet
Include task ID, observed facts, evidence links, impact, options, recommendation, deadline, and exact decision required. Do not ask vague questions.

## Independence
Implementers cannot approve their own high-risk work. Reviewer and QA roles must be independent of the change author where practical. If staffing is constrained, document the residual risk and require owner acceptance for high-risk exceptions.

## Audit
Record who authorized what, on which evidence, under which policy version. Never infer approval from silence.
