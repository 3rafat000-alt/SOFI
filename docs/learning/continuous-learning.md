# Continuous Learning and Self-Improvement

## Objective
Improve delivery quality through evidence-based feedback, not uncontrolled self-modification.

## Learning loop
Capture outcome → compare against acceptance criteria → classify defect or success pattern → identify root cause → propose lesson → validate against prior cases → review → publish versioned guidance → measure subsequent outcomes.

## Evidence sources
Test failures, escaped defects, review findings, incidents, cycle time, rework, task estimation error, flaky tests, accessibility findings, and owner feedback. Exclude secrets and unnecessary personal data.

## Memory model
Separate project facts, task history, reusable engineering lessons, and policy. Attach provenance, timestamp, confidence, scope, expiry/revalidation date, and access classification. Prefer retrieval of source artifacts over copying stale summaries.

## Safety boundaries
Agents may draft lessons and propose changes to prompts/checklists. They may not autonomously modify system policy, permission boundaries, release gates, security rules, or owner preferences. Changes require review, versioning, tests, and rollback.

## Evaluation
Measure whether a lesson reduces recurrence without increasing false positives, latency, cost, or quality regressions. Retire stale or contradicted lessons. Do not reward agents for fabricated certainty, excessive activity, or superficial test counts.
