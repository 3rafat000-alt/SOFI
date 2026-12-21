# Risk Classification
- **R0 Routine:** documentation or isolated refactor with no behavior change.
- **R1 Standard:** ordinary UI/API feature with bounded impact.
- **R2 Elevated:** authentication, authorization, personal data, external integrations, schema changes, or performance-sensitive paths.
- **R3 Critical:** payments, wallet/ledger, cryptography, production access, irreversible data operations, or broad security boundary changes.

Higher risk requires deeper independent review, test coverage, evidence, and approvals. R3 requires domain specialist and independent QA/security review as applicable. Production and material business-risk decisions remain owner-reserved.
