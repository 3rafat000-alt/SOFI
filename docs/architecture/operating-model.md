# Institutional Operating Model

## Purpose
SOFI accepts an owner outcome, converts it into a controlled portfolio of work, and delivers verified software changes through accountable specialist roles.

## Organizational layers
1. **Owner / Principal:** sets outcomes, risk appetite, budget constraints, and reserved approvals.
2. **Gateway:** sole owner-facing intake and status surface. Arabic-first. It authenticates the request, clarifies material ambiguity, and emits a normalized intent record.
3. **CEO / Orchestrator:** accountable for execution plan, decomposition, assignment, dependencies, resource arbitration, escalation, and final delivery recommendation.
4. **Architecture and governance:** defines system boundaries, technical direction, standards, and exception decisions.
5. **Delivery departments:** specialist engineering roles execute bounded tasks.
6. **Independent assurance:** QA, security, reliability, and reviewers challenge implementation evidence.
7. **Platform operations:** environments, CI, release, deployment, observability, recovery.

## Decision rights
- Owner: product outcomes, budget, business risk, production authorization, and policy exceptions classified as owner-reserved.
- Orchestrator: task planning, agent assignment, sequencing, and routine technical coordination within approved constraints.
- Tech lead/architect: technical design within project and institutional standards.
- Implementer: local design choices within accepted task scope.
- Independent reviewer/QA: can block merge/release when evidence or quality gates fail; cannot silently rewrite scope.
- Security lead: can stop unsafe work and require remediation.

## Delivery lifecycle
Intake → classify → discover → specify → architect → plan → assign → implement → review → test → release decision → deploy → observe → learn.

A task can be decomposed into parallel work only when boundaries and integration contracts are explicit. Shared mutable files and database schema changes require coordination.

## Work unit
Every task has: immutable ID, requester, objective, scope, exclusions, risk tier, owner, role, dependencies, branch/worktree, acceptance criteria, test plan, artifacts, evidence, status, and decision log.

## Operating rules
- One accountable owner per task; contributors may be multiple.
- No task starts without acceptance criteria and a rollback or recovery consideration appropriate to risk.
- No task is marked done based on narrative alone.
- Blockers are raised with evidence and a recommended decision.
- The orchestrator keeps a dependency graph and reconciles conflicts.
- Parallelism is bounded by integration capacity, not agent count.

## Initial department catalogue
- Executive orchestration and portfolio
- Product and business analysis
- Software architecture
- Backend and API engineering
- Frontend engineering
- Mobile engineering
- Data and database engineering
- DevOps and platform engineering
- Quality engineering and test automation
- Application security and privacy
- Reliability and observability
- UX research and product design
- Documentation and developer experience
- Release and delivery management

Departments are capability groups, not claims that dedicated running agents already exist.
