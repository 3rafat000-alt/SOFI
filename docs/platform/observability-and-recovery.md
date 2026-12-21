# Observability and Recovery

## Signals
Collect service availability, latency, error rate, saturation, queue depth, task throughput, agent failures, retry rates, and resource/cost consumption. Logs must be structured and redacted.

## Health
Separate liveness from readiness. Readiness checks dependencies needed to serve traffic; avoid cascading failure from optional dependencies.

## Recovery
Document backup scope, frequency, retention, encryption, restore procedure, RPO, and RTO. Test restores periodically. A backup without a verified restore is not proven recovery.

## Incident lifecycle
Detect → classify → contain → communicate → recover → validate → postmortem → track corrective actions. Preserve evidence and avoid blame.
