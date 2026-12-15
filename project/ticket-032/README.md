# Ticket 032: Fix mobile responsive layout overflow on Clonerd Docs portal

- **ID**: ticket-032
- **Owner**: tom-sapletta-com
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-15

## Goal and scope

Add a mobile responsive breakpoint (`@media (max-width: 860px)`) and flex/overflow containment (`min-width: 0`, `overflow-x: clip`) to `public/index.html` and `public/device-activation/index.html` to eliminate the 348px horizontal overflow on mobile viewports (`390×844`), and replace stale `.clonerd.com.local` URLs in `public/device-activation/index.html` `<noscript>` header with production `.clonerd.com` URLs.

## Acceptance criteria

- [x] AC-01: `public/index.html` and `public/device-activation/index.html` render on desktop (`1440×900`) and mobile (`390×844`) with `overflowX: 0`.
- [x] AC-02: `./project/governance-check.sh` passes with 0 errors.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
