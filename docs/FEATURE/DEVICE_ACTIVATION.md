# Device Activation & Pairing (Aktywacja i parowanie urządzeń)

## Overview & Architecture

Device Activation connects distributed physical or virtual machines (laptops, developer workstations, edge nodes, headless servers) to a Clonerd cloud identity or central management plane without passing long-lived credentials, master passwords, or raw private keys over the network.

Each machine maintains an autonomous local runtime (`CLONERD_ROLE=local`) capable of:
1. Generating a bounded, time-limited device pairing grant code (`[A-Z0-9]{4}-[A-Z0-9]{4}`).
2. Registering an asymmetric key pair and hardware/platform fingerprint.
3. Conducting local resource discovery: MCP servers, LLM inference endpoints (Ollama, local vLLM, LiteLLM), and active AI tool sessions.
4. Completing mutual identity verification through the user's central browser session.

---

## The Device Pairing Flow

```mermaid
sequenceDiagram
    autonumber
    participant Local as Local Device (app.clonerd.local)
    participant User as User Browser (app.clonerd.com)
    participant Central as Central Identity (user.clonerd.com)

    Local->>Local: Generate keypair & grant code (e.g. ABCD-EFGH)
    Local->>Local: Expose pending pairing state
    User->>Local: Read code from local screen/terminal
    User->>Central: Submit code via "Aktywuj / Dodaj urządzenie"
    Central->>User: Return device preview (Label, Platform, Fingerprint)
    User->>Central: Confirm approval ("To moje urządzenie")
    Central->>Local: Exchange signed attestation / issue session grant
    Local->>Local: Unlock runtime & enable encrypted sync
```

### 1. Code Generation
When a local Clonerd instance starts or requests linking:
- The device initializes an ephemeral pairing request in memory/database.
- It displays a human-readable 8-character pairing code formatted as `XXXX-YYYY` (e.g., `ABCD-EFGH`).
- The code expires after a bounded lifetime (typically 10–15 minutes).

### 2. Code Submission & Preview
In the web application under **CONFIG / Urządzenia** (`data-component="device-activate"`):
- The user inputs the code in `<form data-form="platform-grant">`.
- The system calls `GET /identity/grants/{CODE}` to retrieve device metadata:
  - **Label / Hostname**: e.g., `MacBook-Pro-Tom`, `dev-workstation-01`.
  - **Platform**: `linux`, `macos`, `windows`.
  - **Cryptographic Fingerprint**: SHA-256 public key hash.

### 3. Explicit Approval & Security Consent
Before any grant is issued, the user must review the device summary and confirm consent:
```html
<form data-form="platform-approve">
  <input type="checkbox" required> To moje urządzenie. Kod i nazwa są zgodne z aplikacją.
  <button type="submit">Zatwierdź aktywację</button>
</form>
```
Calling `POST /identity/approve` validates the code, issues an identity device record, and authorizes syncing.

---

## Local Scanning (MCP, LLM & AI Accounts)

Once a device is paired or running locally, operators can trigger a system scan via `device.scan`:
- **MCP Servers**: Inspects running Model Context Protocol servers configured in Claude Desktop, Cursor, or Clonerd host daemons.
- **Local LLM Providers**: Probes Ollama (`http://localhost:11434`), LiteLLM proxies, and hardware acceleration status.
- **AI Tool Accounts**: Discovers CLI tokens and runtime identities without exposing secret values.

---

## Device Revocation & Lifecycle

- **Revocation**: At any time, an operator can revoke an activated device via `POST /identity/devices/{device_id}/revoke`. Revocation immediately invalidates downstream tokens and drops synchronization privileges.
- **Zero Raw Secrets**: API connectors, unlock passwords, and provider private keys remain stored locally in encrypted keyrings or SQLite, never reflected in URLs, DSLs, or public logs.

---

## Related Error Runbooks & Views

- [`/views/devices`](/views/devices): View catalog documentation for the Urządzenia management console.
- [`/errors/ERR_AUTH_UNAUTHORIZED`](/errors/ERR_AUTH_UNAUTHORIZED): Authentication failures during device pairing.
- [`/domain-routing`](/domain-routing): Domain isolation between `app.clonerd.com`, `user.clonerd.com`, and local instances.
