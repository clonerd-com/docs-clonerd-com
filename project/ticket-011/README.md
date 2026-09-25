# Ticket 011: standardize central documentation to wellmanifest docs v2

- **ID**: ticket-011
- **Owner**: agent:antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-25

## Goal and scope

Standardize central documentation catalog in `docs/` according to `wellmanifest/docs` (Compact Profile v2, DOCS-009).
- Update `docs/README.md` central index with JSON frontmatter and 4 standard sections.
- Add `docs/FEATURE/CLUSTER_FLEET_MANAGER.md` documenting cluster fleet orchestration, tenant migration, and Cloudflare DNS inline IP editing.
- Add `docs/FEATURE/AUTONOMOUS_TICKET_MANAGEMENT.md` documenting Koru closed-loop runner, Planfile 60s bidirectional sync, SubLLM security triage, and prompt injection defense.
- Add `docs/FEATURE/ANNUAL_UPTIME_CALENDAR.md` documenting the 53-week GitHub-style uptime calendar with DDoS indicators.
- Standardize `docs/FEATURE/ADMIN_INVITE_CODE.md` with JSON frontmatter and 4 standard sections.
- Standardize `docs/FEATURE/DEMO_MODE_DATABASE.md` with JSON frontmatter and 4 standard sections.
- Standardize `docs/FEATURE/ADMIN_ENTITLEMENTS_AND_PAYWALL.md` with JSON frontmatter and 4 standard sections.
- Standardize `docs/FEATURE/DEVICE_ACTIVATION.md` with JSON frontmatter and 4 standard sections.
- Standardize `docs/ARCHITECTURE/URL_AND_DOMAIN_ROUTING.md` and `docs/ARCHITECTURE/ACCESS_CONTROL_AND_ENTITLEMENTS.md` with JSON frontmatter and 4 standard sections.

## Acceptance criteria

- [x] AC-01: `docs/README.md` updated adhering to `wellmanifest/docs` v2.
- [x] AC-02: New feature docs added for Cluster Fleet Manager, Ticket Autonomy, and Annual Uptime Calendar.
- [x] AC-03: Existing feature and architecture docs standardized to wellmanifest/docs v2.
- [x] AC-04: `./project/governance-check.sh` passes with 0 errors.

## Tracking boundary

This directory contains the minimal reviewed intent.
