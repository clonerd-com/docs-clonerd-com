# Ticket 006: assign generated documentation site ownership

- **ID**: ticket-006
- **Owner**: agent:codex
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-22

## Goal and scope

The documentation compiler writes generated static pages under `public/`, but
the adoption manifest assigns neither that output tree nor an explicit owner.
Add `public/**` to the integration workstream in both manifest projections so
the compiler and its generated website artifacts can be changed and validated
as one delivery.

SESSION_EXECUTION_AUTHORIZATION: the user requested documentation navigation,
OneDev/Validator delivery, then a detailed investigation and repair. The audit
found copied application CI requiring absent server/, tests/, requirements.lock
and desktop/ inputs. Replace that workflow with standalone compiler verification
on Python 3.12/3.13 and remove the inapplicable manual desktop build. Preserve both
required governance checks. UI changes and deployment remain separate stages.

## Acceptance criteria

- [x] AC-01: Generated documentation output `public/**` is owned by the
  integration workstream in both manifest projections.
- [x] AC-02: The manifest remains schema-valid and the governance gate passes.
- [x] AC-03: CI verifies the standalone compiler without absent app dependencies.
- [x] AC-04: The same dependency-free verification command is usable by OneDev.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
