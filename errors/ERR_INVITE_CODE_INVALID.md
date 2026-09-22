# ERR_INVITE_CODE_INVALID: Administrator invite code is missing or invalid

## Error DSL

```log-error-dsl
{
  "code": "ERR_INVITE_CODE_INVALID",
  "category": "SECURITY",
  "severity": "ERROR",
  "title": "Administrator invite code is missing or invalid",
  "meaning": "A user registration attempt was rejected because the submitted invite code does not match the configured CLONERD_INVITE_CODE.",
  "causes": [
    "The user did not supply an invite code during registration on a cloud instance",
    "The supplied invite code contains a typo or has expired",
    "The server environment variable CLONERD_INVITE_CODE was rotated or incorrectly set"
  ],
  "remediation": [
    "Verify the invite code received from your system administrator",
    "On local development instances, ensure CLONERD_ROLE=local or provide the default invite code",
    "Administrators should check deployment/.env for the active CLONERD_INVITE_CODE setting"
  ],
  "relatedEventTypes": [
    "auth_attempted",
    "auth_failed",
    "error_raised"
  ]
}
```

## Situation

During user registration at `https://app.clonerd.com/` or `https://user.clonerd.com/` (tab "Utwórz konto"), the backend validated the submitted `invite_code` field against the system setting `CLONERD_INVITE_CODE`. The check failed and registration was refused with HTTP 403 / 400.

## Meaning

Cloud-based Clonerd environments require an administrator invite code to enforce access boundaries and resource usage controls. Without a matching code, accounts cannot be provisioned.

## Safe Resolution

1. If you are an end user: contact your Clonerd cluster administrator to obtain a valid invite code.
2. If you are an operator: check the current value of `CLONERD_INVITE_CODE` in your deployment `.env` file or container environment.
3. If running locally: verify `CLONERD_ROLE=local` to bypass or simplify invite code restrictions.
