# ERR_AUTH_UNAUTHORIZED: Authentication credentials missing or invalid

## Error DSL

```log-error-dsl
{
  "code": "ERR_AUTH_UNAUTHORIZED",
  "category": "AUTHENTICATION",
  "severity": "WARNING",
  "title": "Authentication credentials missing or invalid",
  "meaning": "The request attempted to access a protected tenant or endpoint without a valid session token.",
  "causes": [
    "Session cookie expired or was not provided in request headers",
    "Invalid or malformed Bearer token",
    "User logged out from another session or was deactivated"
  ],
  "remediation": [
    "Redirect user to the login panel (/auth=login)",
    "Re-authenticate with valid credentials to obtain a fresh session token"
  ],
  "relatedEventTypes": [
    "auth_attempted",
    "auth_failed"
  ]
}
```

## Situation

An unauthenticated request was sent to a protected route under `https://app.clonerd.com/` or `https://api.clonerd.com/`.

## Meaning

Access is forbidden until the client presents valid identity credentials.

## Safe Resolution

1. Navigate to the login panel.
2. Enter your email and password to re-establish an authenticated session.
