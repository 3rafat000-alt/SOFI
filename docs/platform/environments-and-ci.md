# Environments and Continuous Integration

## Environment responsibilities
- Local: fast feedback, synthetic data, isolated services.
- Build/CI: reproducible clean builds, static checks, tests, artifact creation.
- Integration/Test: shared service integration and controlled end-to-end testing.
- Staging: production-like validation with masked/synthetic data.
- Production: owner-authorized release target.

## CI baseline
Run on pull requests and main pushes: repository validation, secret scanning, format/lint/type checks when language projects are present, tests, dependency review, and artifact provenance. Fail closed on required checks.

## Reproducibility
Pin toolchains and dependencies. Cache only safe derived artifacts. Record commit SHA, tool versions, test reports, and build artifact digest.

## Isolation
Use separate credentials and data per environment. Production credentials must never be available to pull-request jobs from untrusted forks. Do not deploy from unreviewed branches.
