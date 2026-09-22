# Demo Mode & Isolated Database Auto-Reset

## Overview & Purpose

Clonerd provides a dedicated **Demo Mode** (`mode=demo`) designed to let prospective users, evaluators, and reviewers interact with fully populated systems (mock accounts, digital twins, AI providers, active workspaces) without impacting actual user data or requiring prior configuration.

Key guarantees of Demo Mode:
1. **Zero Contamination**: All actions in demo mode are bound to an isolated demo database (`demo.sqlite3`). The primary user database (`clonerd.sqlite3` or production PostgreSQL) is never modified.
2. **Deterministic Reset on Entry**: Every time the user switches into Demo Mode (via topbar selector `mode.set=demo` or URL query parameter `?mode=demo`), the system automatically resets the demo database to a pristine initial snapshot cloned from `demo-template.sqlite3`.
3. **Exploratory Freedom**: Users can create, edit, or delete accounts, twins, and configurations during their demo session. When they switch back to `user` or `auto` mode, their real data is restored intact. If they later return to `demo` mode, a fresh demo dataset is generated.

## Technical Architecture

```
                       ┌──────────────────────────────┐
                       │   Client UI (app / user)     │
                       │     Topbar Mode Selector     │
                       └──────────────┬───────────────┘
                                      │
                         mode=demo    │    mode=user / auto
                                      ▼
                       ┌──────────────────────────────┐
                       │      Clonerd App Server      │
                       │       (Local / Cloud)        │
                       └──────┬────────────────┬──────┘
                              │                │
             Clone on Entry   │                │ Normal Queries
                              ▼                ▼
     ┌──────────────────────────────────┐   ┌──────────────────────────────┐
     │      demo-template.sqlite3       │   │  clonerd.sqlite3 / Postgres  │
     │   (Pristine Reference Data)      │   │    (Live User Database)      │
     └────────────────┬─────────────────┘   └──────────────────────────────┘
                      │ copy
                      ▼
     ┌──────────────────────────────────┐
     │          demo.sqlite3            │
     │   (Active Demo DB - ephemeral)   │
     └──────────────────────────────────┘
```

### Backend Reset Mechanism

When a request arrives with `mode=demo`:
1. If the previous mode was not `demo`, the server triggers `reset_demo_database()`.
2. The server disconnects any active sqlite connection pools targeting `demo.sqlite3`.
3. `demo.sqlite3` and associated WAL files (`demo.sqlite3-wal`, `demo.sqlite3-shm`) are safely unlinked and replaced with a fresh copy of `demo-template.sqlite3`.
4. Subsequent operations within the session query and mutate `demo.sqlite3`.

### UI Integration

- Mode switching is handled via the mode selector in the topbar (`user`, `demo`, `auto`).
- Redundant manual reset buttons are avoided; the transition to `demo` is self-resetting.
- If an issue occurs during database cloning, the server emits error `ERR_DEMO_DB_RESET_FAILED`.

## Troubleshooting & Related Runbooks

- If demo database cloning fails (e.g. file lock or permission issue), consult:
  [`ERR_DEMO_DB_RESET_FAILED`](../../errors/ERR_DEMO_DB_RESET_FAILED.md).
