# API Contracts and OpenAPI

OpenAPI is the canonical machine-readable contract for HTTP APIs. Keep schemas, examples, authentication, error responses, and deprecation policy versioned with code.

## Workflow
1. Define or update OpenAPI before or alongside implementation.
2. Validate the specification in CI.
3. Generate client types/SDKs where beneficial; do not hand-edit generated output.
4. Run compatibility checks against the previous released contract.
5. Publish docs from the exact released specification.

Scalar may be used as an API reference UI when approved. Scalar is documentation presentation, not a replacement for OpenAPI governance or authentication policy. Do not expose private schemas or production secrets in public docs.
