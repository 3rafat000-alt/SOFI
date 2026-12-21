# ADR 0001: Establish the SOFI Institutional Baseline
- Status: Accepted as initial repository baseline
- Date: 2026-12-21

## Context
SOFI is being rebuilt as an owner-governed software institution. The repository needs an operating system for future runtime implementation without misrepresenting specifications as deployed capabilities.

## Decision
Establish role contracts, authority/security policies, engineering standards, task/evidence schemas, OpenCode instructions, and lightweight CI validation first. GitHub is canonical remote source. Git branches/worktrees are the default concurrency model; jj remains optional pending a trial.

## Consequences
The repository is useful immediately as a governance and agent-instruction baseline. It is not yet an autonomous production agency. Runtime implementation follows the staged blueprint and acceptance gates.

## Revisit when
Gateway/orchestrator prototype exists, team scale changes, or evidence shows process overhead is excessive.
