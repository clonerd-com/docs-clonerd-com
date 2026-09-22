# Ticket 006: assign generated documentation site ownership

- **ID**: ticket-006
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-22

## Goal and scope

The documentation compiler writes generated static pages under `public/`, but
the adoption manifest assigns neither that output tree nor an explicit owner.
Add `public/**` to the integration workstream in both manifest projections so
the compiler and its generated website artifacts can be changed and validated
as one delivery.

This ticket is authorized by the user's request to add app-like top navigation
and a language selector to the documentation portal. It only repairs the path
ownership needed for that follow-up implementation; it does not change the
documentation UI itself.

## Acceptance criteria

- [x] AC-01: Generated documentation output `public/**` is owned by the
  integration workstream in both manifest projections.
- [x] AC-02: The manifest remains schema-valid and the governance gate passes.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
