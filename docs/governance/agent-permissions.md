# Agent Permission Model

Permissions are assigned per role, project, task, environment, and time window. Role names do not automatically grant access.

## Permission tiers
- P0 Read-only: inspect files, docs, tests, and status.
- P1 Local write: modify assigned workspace paths and run approved local commands.
- P2 Integration: create branches/PRs and update task artifacts.
- P3 Release operator: execute approved release steps in designated environment.
- P4 Owner-reserved: production authorization, billing, policy exceptions, credentials, destructive operations.

P4 is never granted to autonomous agents as standing permission.

## Controls
- Explicit tool allowlists and path scopes.
- No privilege escalation through prompt text.
- Credentials are separate from model context.
- Time-bound access with revocation and audit.
- External network and package installation are controlled by project policy.
- Human approval before irreversible or externally visible side effects.

## Denial behavior
If permission is missing, stop, explain the exact denied action and why it is needed, then request an authorized approval through Gateway. Never route around a denial.
