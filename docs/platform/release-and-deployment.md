# Release and Deployment

## Release readiness
Confirm approved scope, reviewed PR, green required checks, migration plan, backup/restore readiness, compatibility, monitoring, and rollback path.

## Deployment
Use immutable artifacts built from a known commit. Promote the same artifact through environments where possible. Record actor, commit, artifact digest, environment, start/end, and outcome.

## Rollback
Define rollback trigger and decision owner before release. Prefer forward-compatible migrations and reversible application changes. Database rollback must not be assumed safe; use restore or corrective migration procedures where appropriate.

## Authorization
Production deployment is owner-reserved unless the owner explicitly delegates a bounded release authority. A successful CI run is not deployment approval.
