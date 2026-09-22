# ERR_DEMO_DB_RESET_FAILED: Demo database auto-reset or cloning failed

## Error DSL

```log-error-dsl
{
  "code": "ERR_DEMO_DB_RESET_FAILED",
  "category": "STORAGE",
  "severity": "ERROR",
  "title": "Demo database auto-reset or cloning failed",
  "meaning": "The server failed to unlink, recreate, or copy the demo template database when entering demo mode.",
  "causes": [
    "File system permission error preventing write access to demo.sqlite3 in the data directory",
    "Active SQLite lock or unfinished transaction preventing file unlinking",
    "Missing demo-template.sqlite3 template database"
  ],
  "remediation": [
    "Verify file permissions on the CLONERD_DATA_DIR folder",
    "Ensure demo-template.sqlite3 exists and is readable",
    "Restart the application process to release any lingering database file handles"
  ],
  "relatedEventTypes": [
    "demo_db_reset_started",
    "demo_db_reset_failed",
    "error_raised"
  ]
}
```

## Situation

A user navigated to demo mode (`mode=demo`). The server attempted to reset `demo.sqlite3` from `demo-template.sqlite3`, but encountering an OS file system error or lock conflict.

## Meaning

The demo session could not be reset cleanly. To prevent state corruption or undefined behavior, the operation failed.

## Safe Resolution

1. Check container or server logs for file lock or permission errors.
2. Confirm that `demo-template.sqlite3` exists in the assets / data directory.
3. Check permissions on `/data` or `.dev-data/`.
