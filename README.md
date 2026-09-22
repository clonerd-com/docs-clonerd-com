# docs-clonerd-com

Documentation, system guides, runbooks and knowledge base for the Clonerd platform.

- **Canonical Public Domain**: `https://docs.clonerd.com`
- **Local Development Domain**: `https://docs.clonerd.com.local`
- **Governance**: Governed under `wellmanifest/docs`, `wellmanifest/logs`, and `wellmanifest/new-project` runtime standards via `wellman`.

## Documentation Structure

Conforming to `wellmanifest/docs`:

- [`docs/README.md`](docs/README.md) - Documentation Index & Catalog
- [`docs/FEATURE/ADMIN_INVITE_CODE.md`](docs/FEATURE/ADMIN_INVITE_CODE.md) - Administrator Invite Code (`CLONERD_INVITE_CODE`)
- [`docs/FEATURE/DEMO_MODE_DATABASE.md`](docs/FEATURE/DEMO_MODE_DATABASE.md) - Demo Mode & Isolated Database Auto-Reset
- [`docs/ARCHITECTURE/URL_AND_DOMAIN_ROUTING.md`](docs/ARCHITECTURE/URL_AND_DOMAIN_ROUTING.md) - Domain Projects and LAN Routing Map

Conforming to `wellmanifest/logs`:

- [`contracts/logs.contract.json`](contracts/logs.contract.json) - Structured Log Contract
- [`errors/README.md`](errors/README.md) - Error Catalog Index
- [`errors/ERR_INVITE_CODE_INVALID.md`](errors/ERR_INVITE_CODE_INVALID.md) - Runbook for invalid invitation code
- [`errors/ERR_DEMO_DB_RESET_FAILED.md`](errors/ERR_DEMO_DB_RESET_FAILED.md) - Runbook for demo DB reset issues
- [`errors/ERR_AUTH_UNAUTHORIZED.md`](errors/ERR_AUTH_UNAUTHORIZED.md) - Runbook for authentication errors

## Local Development & Preview

The static documentation portal is located in `public/` and served directly by Caddy edge proxy:

```bash
# Verify standards compliance
wellman check --root .
./project/governance-check.sh
```
