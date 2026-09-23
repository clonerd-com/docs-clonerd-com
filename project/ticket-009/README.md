# Ticket 009: Document access control admin entitlements and domain routing via DSL

- **ID**: ticket-009
- **Owner**: antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: VALIDATION
- **Created**: 2026-09-23

## Goal and scope

Create comprehensive architecture and feature documentation describing multi-domain routing, identity lifecycle, admin entitlement gating, and team founder delegation using declarative Semcod DSL (`docs/dsl/entitlements-access.dsl.json`) with Mermaid diagrams and domain projection mappings.

## Acceptance criteria

- [x] AC-01: Scope is approved by a human owner.
- [x] AC-02: Formulate declarative DSL specification `docs/dsl/entitlements-access.dsl.json` conforming to `semcod.access-control.dsl/v1`.
- [x] AC-03: Create `docs/ARCHITECTURE/ACCESS_CONTROL_AND_ENTITLEMENTS.md` with state machine and sequence diagrams.
- [x] AC-04: Update `docs/ARCHITECTURE/URL_AND_DOMAIN_ROUTING.md` with `admin.clonerd.com` and `pay.clonerd.com`.
- [x] AC-05: Create `docs/FEATURE/ADMIN_ENTITLEMENTS_AND_PAYWALL.md` detailing API error codes, paywall redirects, and demo isolation.
- [x] AC-06: Verification and governance checks pass cleanly.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
