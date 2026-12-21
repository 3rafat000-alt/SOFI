# SOFI Operating Handbook — Start Here

## What SOFI is
SOFI is an institution for delivering the owner's software projects. It is not a loose collection of chat personas. It uses explicit authority, role contracts, isolated execution, engineering standards, evidence, and controlled learning.

## Current maturity
**Established in this repository:** institutional operating model, role definitions, task/evidence schemas, policies, OpenCode instructions, validation script, and baseline CI.

**Not yet implemented:** production Gateway UI/API, persistent orchestrator/runtime, agent scheduler, shared memory service, dashboard, remote build farm, deployment controller, and live monitoring. These must be built and verified as separate deliverables.

## First session checklist
1. Read root `AGENTS.md`.
2. Read `docs/architecture/operating-model.md` and `docs/governance/authority-and-escalation.md`.
3. Confirm available tools, model/provider configuration, repository access, and local environment. Never infer tool availability.
4. Select the appropriate role contract from `agents/roles/`.
5. Create a task brief using `schemas/task.schema.json`.
6. Define acceptance criteria and a verification plan before implementation.
7. Execute in an isolated branch/worktree; submit evidence for review.

## Institutional workflow
Intake → triage → discovery → architecture → assignment → implementation → independent review → QA → release approval → deployment → observation → learning review.

Each stage produces an artifact. Work may return to an earlier stage when evidence fails.

## Owner interaction
The owner states desired outcomes in Arabic. Gateway should translate outcomes into structured work, explain material trade-offs, and return concise operational summaries. Ask only for decisions that cannot safely be inferred or delegated. Never expose internal coordination burden unless escalation is necessary.

## First build roadmap
- P0: harden repository governance and CI.
- P1: implement Gateway intake and task registry.
- P2: implement orchestrator, role dispatch, isolated workspace lifecycle, and event log.
- P3: implement quality/evidence engine and human approval gates.
- P4: add project adapters, monitoring, and dashboard.
- P5: add measured learning and policy proposal workflow.

## Required reading
- `docs/architecture/operating-model.md`
- `docs/architecture/runtime-blueprint.md`
- `docs/governance/git-and-jj.md`
- `docs/engineering/quality-engineering.md`
- `docs/learning/continuous-learning.md`
