# Ticket 005: process uri standalone documentation compiler

- **ID**: ticket-005
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-22

## Goal and scope

Implement standalone documentation pages for every system process URI (`proc://`):
1. **Process URI documentation extraction**: Create `docs/compiler/proc2md.py` to extract all unique CQRS process URIs from the Semcod View-Logic DSL.
2. **Dedicated process page per URI**: Generate standalone documentation including canonical URI, code URN, caller views, parameters/payload, required role permissions, and Mermaid sequence diagram.
3. **Cross-linking between Views and Processes**: Link every CQRS action in view documentation directly to its dedicated process page.
4. **Validation and governance**: Ensure `--check` verifies both view and process documentation with 0 legacy drift, and passes all governance checks.

## Acceptance criteria

- [x] AC-01: Extractor and compiler generate standalone documentation for every CQRS process URI.
- [x] AC-02: Every process doc contains canonical URI, code URN, view relations, role permissions, and sequence diagrams.
- [x] AC-03: View tables link CQRS actions to their dedicated process documentation.
- [x] AC-04: Pipeline `--check` verifies process documentation with zero drift.
- [x] AC-05: Passes `./project/governance-check.sh` with 0 errors and 0 warnings.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
