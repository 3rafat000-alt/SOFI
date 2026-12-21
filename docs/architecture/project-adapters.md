# Project Adapter Contract

A project adapter connects SOFI to a software repository and its delivery environment without embedding project-specific assumptions in the institution core.

## Required capabilities
- Repository identity and default branch discovery.
- Language/framework/toolchain detection with explicit version evidence.
- Build, lint, type-check, test, and security command catalogue.
- Local and remote environment metadata.
- Secret references (never secret values).
- Deployment target and release procedure references.
- Health checks, rollback mechanism, and ownership map.

## Adapter manifest
Each adapter declares schema version, project ID, repository URL, permitted paths, commands, environment names, risk classifications, required approvals, and artifact locations.

## Isolation
Project workspaces must not share writable state by default. Cross-project access is denied unless explicitly granted. Exclude generated dependencies, build outputs, secrets, and customer data from context uploads.

## Validation
An adapter is not active until discovery is reviewed, commands are reproducible, credentials are scoped, and a dry-run passes. Adapter output is data, not authority.
