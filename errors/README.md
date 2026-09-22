# Diagnostic Error Runbooks

This directory contains actionable runbooks for errors emitted across Clonerd services, conforming to the `wellmanifest/logs` standard.

| Error Code | Category | Severity | Description |
|---|---|---|---|
| [`ERR_INVITE_CODE_INVALID`](ERR_INVITE_CODE_INVALID.md) | `SECURITY` | `ERROR` | The submitted administrator invitation code is missing or invalid. |
| [`ERR_DEMO_DB_RESET_FAILED`](ERR_DEMO_DB_RESET_FAILED.md) | `STORAGE` | `ERROR` | Auto-reset or cloning of the demo sqlite database failed. |
| [`ERR_AUTH_UNAUTHORIZED`](ERR_AUTH_UNAUTHORIZED.md) | `AUTHENTICATION` | `WARNING` | The request lacks valid authentication credentials or session cookie. |
