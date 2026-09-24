# Ticket 010: document device activation and pairing guides and routes

- **ID**: ticket-010
- **Owner**: agent:gemini
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-24

## Goal and scope

SESSION_EXECUTION_AUTHORIZATION: User requested: "kontynuuj, napraw docs https://docs.clonerd.com.local/device-activation".
The URL `https://docs.clonerd.com.local/device-activation` previously returned 404 because the device activation and pairing guide was missing from the documentation repository.

1. Create `docs/FEATURE/DEVICE_ACTIVATION.md` detailing:
   - Device pairing and activation flow with Mermaid sequence diagram.
   - Code entry and grant preview (`[A-Z0-9]{4}-[A-Z0-9]{4}`).
   - Verification of platform, label, and public key fingerprint.
   - Consent and security safeguards against fraudulent activation.
   - Local device scanning (MCP servers, local LLM models, AI tool accounts).
   - Revocation mechanism via `/identity/devices/{device_id}/revoke`.
2. Create `public/device-activation/index.html` styled consistently with existing guides.
3. Update `public/index.html` to link to `/device-activation` in sidebar and main card grid.
4. Update sidebars of existing guides (`admin-invite-code`, `demo-mode`, `domain-routing`) to include the link.

## Acceptance criteria

- [x] AC-01: Markdown feature guide exists in `docs/FEATURE/DEVICE_ACTIVATION.md`.
- [x] AC-02: Static HTML guide exists in `public/device-activation/index.html`.
- [x] AC-03: `public/index.html` and guide sidebars link to `/device-activation`.
- [x] AC-04: Documentation verification and governance checks pass.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
