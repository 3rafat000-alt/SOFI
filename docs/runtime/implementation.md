# SOFI Runtime

## Delivered components
- Arabic-first HTTP Gateway: health, intake, task registry, events and learning APIs.
- CEO intent router and SQLite persistent task/event registry (WAL).
- OpenCode CLI agent adapter with explicit opt-in and timeout.
- Git worktree manager constrained to a configured projects root.
- Evidence-gated learning proposals; policies are never auto-promoted.
- Dashboard polling the API every five seconds.
- Unit tests and CI checks.

## Local setup
Python 3.11+ is required.
```sh
python -m venv .venv
. .venv/bin/activate
pip install -e .
python -m sofi.cli serve
```
Gateway: http://127.0.0.1:8765. Serve `dashboard/index.html` from a local static server and configure a same-origin reverse proxy to the Gateway.

## Safety boundary
Agent execution is disabled unless `SOFI_EXECUTION_ENABLED=true`. Enable only on a trusted host after installing and configuring OpenCode. The API has no authentication; keep it loopback-only or put an authenticated reverse proxy in front. Do not expose it directly to the internet. No credentials belong in Git.

## Not yet provided
No persistent background worker/queue, websocket streaming, multi-host scheduler, browser automation, remote environment provisioning, or unattended deployment. Agent calls are synchronous. This repository commit does not install or start services on the owner's computer.
