# Ticket 027: Align documentation with wellmanifest/docs standard

- **ID**: ticket-027
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-27

## Goal and scope

Align repository documentation with `wellmanifest/docs` standard:
1. Ensure all Compact Profile v2 documents conform strictly to schema `wellmanifest.docs/document/v2`, slug `id` format matching filename, valid `evidence` URIs (`repo://`), and size limits (<= 120 lines, <= 600 words).
2. Establish canonical `docs/README.md` documentation catalog and index with relative links to all managed documents.
3. Add Compact Profile v2 documentation for recent production deliverables:
   - `docs/FEATURE/MCP_TWINERD_FLEET_SERVER.md`
   - `docs/BUGFIX/NAVIGATION_DROPDOWN_OVERFLOW.md`
   - `docs/SERVICE/MULTIDOMAIN_E2E_VERIFICATION.md`
4. Update long-form realization plan (`docs/PLAN_REALIZACJI.md`) and master roadmap (`docs/ROADMAP.md`) with latest achievements.
5. Verify 100% compliance with `check.py` from `wellmanifest/docs`.

## Acceptance criteria

- [x] AC-01: All Compact Profile v2 documents have valid frontmatter (`wellmanifest.docs/document/v2`, `repo://` evidence, <= 120 lines).
- [x] AC-02: `docs/README.md` index links all canonical documents.
- [x] AC-03: `wellmanifest/docs` standard checker (`check.py`) passes with `ok: true`, 0 findings, 0 warnings.
- [x] AC-04: Scope is tracked in accordance with governance policies.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
