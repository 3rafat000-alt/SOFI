# SOFI — Software Organization & Foundational Intelligence

SOFI is an owner-governed, AI-assisted software institution designed to deliver software projects through disciplined engineering, explicit accountability, and measurable quality.

## Operating principles

- **Single owner gateway:** the owner communicates through one Arabic-first Gateway; internal agent selection and routing are institution responsibilities.
- **Evidence over claims:** no task is complete without artifacts, test evidence, and a recorded decision.
- **Least privilege:** agents receive only the tools, data, and write scope required for their assignment.
- **Isolated execution:** independent work uses dedicated branches/worktrees and explicit integration gates.
- **Human authority:** learning may propose improvements; policy, security, production, and financial-risk changes require authorized approval.
- **Honest capability boundaries:** specifications are not represented as deployed runtime capabilities.

## Repository map

- `AGENTS.md` — repository-wide instructions for OpenCode and coding agents.
- `opencode.json` — conservative OpenCode project configuration.
- `agents/` — role contracts and agent operating model.
- `docs/` — architecture, engineering, operations, governance, and learning system.
- `policies/` — mandatory institutional controls and acceptance gates.
- `schemas/` — machine-readable task and evidence contracts.
- `scripts/` — local validation and repository health checks.
- `.github/` — CI, issue forms, pull-request templates, and ownership rules.

## Quick start

1. Open this repository in OpenCode.
2. Read `AGENTS.md` and `docs/START-HERE.md` before making changes.
3. Run `python3 scripts/validate_institution.py`.
4. For each assignment, create a scoped task brief using `schemas/task.schema.json`, work on an isolated branch, and attach evidence before integration.

## Maturity statement

This repository establishes the institution's governance, role contracts, operating procedures, validation tooling, and OpenCode-ready instructions. It does **not** claim that a production Gateway, autonomous multi-agent runtime, dashboard, or deployment platform is already implemented. Those are subsequent software deliverables governed by the specifications here.

## Security

Never commit credentials, tokens, private keys, production data, or customer information. See `docs/governance/security-and-trust.md`.

## License

All rights reserved unless the repository owner adds an explicit license. No permission to redistribute or commercially use this repository is granted by default.
