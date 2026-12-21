# Git and Jujutsu Governance

## Source of truth
GitHub is the canonical remote record for source, review, issues, and releases. Local working copies are disposable. The default integration branch is `main`.

## Branch model
Use short-lived branches named `type/task-id-short-description`, e.g. `feat/SOFI-142-gateway-intake`. One independent task per branch. Avoid long-lived personal branches.

## Commit discipline
Use Conventional Commits: `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `build:`, `ci:`, `chore:`, `security:`. Keep commits logically coherent. Do not commit secrets, generated vendor trees, local databases, or environment files.

## Pull requests
Every PR states objective, scope, risk, implementation summary, test evidence, migration/rollback notes, screenshots where relevant, and unresolved limitations. Require review and CI before merge. High-risk work requires domain review plus independent QA/security evidence.

## Git worktrees
Prefer one worktree per concurrently executing task. Name worktrees predictably and map each to one task/branch. Never let agents concurrently edit the same worktree. Integration owner resolves conflicts and reruns affected tests.

## Jujutsu (jj)
Jujutsu may be used as a local VCS frontend only after a team-level compatibility trial. GitHub remains remote source of truth. Do not mix Git and jj mutations concurrently in the same working copy. Define colocated/non-colocated mode, bookmarks, push/pull behavior, and recovery procedure in a project-specific runbook before adoption. Do not make jj a prerequisite for contributors.

## Protected branch target
Enable branch protection/ruleset for main when repository plan/API supports it: PR required, status checks required, conversation resolution, no force pushes, no deletion, and restricted bypass. Verify actual settings; documentation is not enforcement.

## Recovery
Before rewriting refs, capture current SHA and require explicit approval. Prefer revert commits over force-push. Any force update requires a recorded incident reason and expected SHA lease.
