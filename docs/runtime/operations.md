# Runtime operations and trust

- Run as a dedicated unprivileged Linux account.
- Keep Gateway bound to loopback. Add TLS and authentication before remote access.
- Store provider credentials in a local environment file with mode 0600.
- Back up the SQLite state directory; test restores.
- Create one Git worktree per task. Review changes and run tests before merge.
- Treat learning records as proposals. Require reproducible evidence and independent review before policy promotion.
- Do not grant agents production credentials or unrestricted sudo.
