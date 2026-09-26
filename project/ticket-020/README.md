# Ticket 020: Document isolated control plane and koru survival architecture

- **ID**: ticket-020
- **Owner**: human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-26

## Goal and scope

Document zero-trust isolated management plane architecture running on a dedicated bastion server, completely protected against compromise on worker nodes (zero lateral movement), with real-time intrusion alerting via urirun-mail and autonomous remediation via Koru.

## Acceptance criteria

- [x] AC-01: Comprehensive architecture guide created in `docs/ARCHITECTURE/ISOLATED_MANAGEMENT_CONTROL_PLANE_AND_KORU_SURVIVAL.md`.
- [x] AC-02: Governance and stack checks pass via `./project/governance-check.sh`.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
