# Clonerd Documentation Catalog

Welcome to the central documentation and operational guide for Clonerd.

## Canonical Documents

### Feature Specifications & Guides
- [Administrator Invite Code (`CLONERD_INVITE_CODE`)](FEATURE/ADMIN_INVITE_CODE.md) — Explanation of registration access control, invitation codes, production security policies, and environment setup.
- [Demo Mode & Isolated Database Auto-Reset](FEATURE/DEMO_MODE_DATABASE.md) — Architecture of the demo sandbox, SQLite database cloning, reset-on-entry mechanics, and isolation from live user accounts.

### Architecture & Network Map
- [Domain & Service Routing (`*.clonerd.com` & `*.local`)](ARCHITECTURE/URL_AND_DOMAIN_ROUTING.md) — Comprehensive overview of all domain projections, ports, Caddy edge reverse proxy, and local LAN HTTPS setup.

### Operational Error Runbooks (`wellmanifest/logs`)
- [Error Catalog](../errors/README.md) — Indexed list of diagnostic error codes and operational remediation procedures.
  - [`ERR_INVITE_CODE_INVALID`](../errors/ERR_INVITE_CODE_INVALID.md)
  - [`ERR_DEMO_DB_RESET_FAILED`](../errors/ERR_DEMO_DB_RESET_FAILED.md)
  - [`ERR_AUTH_UNAUTHORIZED`](../errors/ERR_AUTH_UNAUTHORIZED.md)
