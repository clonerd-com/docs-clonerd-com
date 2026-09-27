# Ticket 028: Strip invalid frontmatter from long-form architecture documents

- **ID**: ticket-028
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-27

## Goal and scope

Strip invalid Compact Profile v2 frontmatter from long-form technical architectural specifications in `docs/ARCHITECTURE/` so they remain valid narrative reference specifications without causing false-positive size/kind violations against the standard.

## Acceptance criteria

- [x] AC-01: Frontmatter removed from all 8 documents in `docs/ARCHITECTURE/`.
- [x] AC-02: `wellmanifest/docs` standard checker (`check.py`) passes with `ok: true`, 0 findings, 0 warnings.
- [x] AC-03: Scope is tracked in accordance with governance policies.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
