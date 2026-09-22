# Administrator Invite Code (Kod zaproszenia od administratora)

## Overview & Purpose

In Clonerd, user registration on multi-tenant / cloud instances requires a valid **Administrator Invite Code** (`CLONERD_INVITE_CODE`).

This mechanism addresses key security and tenant isolation objectives:
1. **Preventing Open Public Registration**: Public deployment without invite codes allows arbitrary anonymous users to create tenants, consume expensive LLM tokens, or access shared network environments.
2. **Access Control & Quota Management**: Operators distribute invite codes only to authorized team members or pre-approved pilot users.
3. **Multi-Environment Differentiation**:
   - In **Local / Dev** mode (`CLONERD_ROLE=local` or when running with `--dev`): the invite code validation is bypassed or pre-filled with the local default to ease developer experience.
   - In **Cloud / Prod** mode (`CLONERD_ROLE=cloud`): the server strictly enforces `CLONERD_INVITE_CODE` matching. Requests without a valid invite code fail with `ERR_INVITE_CODE_INVALID` (HTTP 403 / 400).

## How It Works

1. During registration on `https://app.clonerd.com` or `https://user.clonerd.com` (under the "Utwórz konto" tab), the user submits:
   - Email address
   - Password (and password confirmation)
   - **Kod zaproszenia od administratora** (`invite_code`)
2. The registration handler verifies the submitted code against the hashed secret configured in the environment.
3. If the code matches, a new user account and personal tenant boundary are provisioned with initial resource quotas.
4. If the code is invalid or missing, registration is rejected immediately, and an audit event is logged.

## Configuration for Administrators

Operators configure the invite code in their deployment `.env` file or orchestrator secret manager:

```bash
# deployment/.env or docker-compose environment
CLONERD_INVITE_CODE="YOUR_SECURE_ADMIN_INVITATION_CODE_HERE"
```

To rotate an invite code:
1. Update `CLONERD_INVITE_CODE` in the `.env` file.
2. Restart the application container:
   ```bash
   docker compose restart app
   ```
Existing users remain registered and authenticated; only new account creation will require the updated code.

## Troubleshooting & Related Runbooks

- If a user reports that their invite code is rejected, consult the runbook:
  [`ERR_INVITE_CODE_INVALID`](../../errors/ERR_INVITE_CODE_INVALID.md).
- To test registration locally without restrictions, ensure `CLONERD_ROLE=local` or verify local dev credentials.
