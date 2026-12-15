# Ticket 031: Register public/** in application workstream

- **ID**: ticket-031
- **Owner**: tom-sapletta-com
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-14

## Goal and scope

Register `public/**` under `coordination.workstreams.application.ownedPaths` in `.governance/manifest.json` so static documentation portal fixes under `public/` pass governance checks.

## Acceptance criteria

- [x] AC-01: `public/**` is registered in `.governance/manifest.json`.
- [x] AC-02: `./project/governance-check.sh` and `wellman check` pass with 0 errors.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
