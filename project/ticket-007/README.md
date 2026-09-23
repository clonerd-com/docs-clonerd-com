# Ticket 007: integrate clonerd-nav unified cross domain navigation

- **ID**: ticket-007
- **Owner**: antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-23

`INTEGRATE_CLONERD_NAV_UNIFIED_CROSS_DOMAIN_NAVIGATION`: Integrate standardized `<clonerd-nav>` component from `menu-clonerd` into the docs portal for cross-domain ecosystem navigation.

## Goal and scope

1. Copy `clonerd-nav.js` and `nerd-mark.png` into `public/`.
2. In `public/index.html`:
   - Load `clonerd-nav.js` in `<head>`.
   - Embed `<clonerd-nav current="docs" mark="nerd-mark.png">` with fallback noscript header.
   - Adjust layout container (`.docs-layout`) to preserve vertical scrolling and sticky sidebar under the top navigation.
3. Verify documentation checks pass (`python -B .github/verify-documentation.py`) and `./project/governance-check.sh` reports 0 errors and 0 warnings.

## Acceptance criteria

- [x] AC-01: `public/clonerd-nav.js` is bundled in documentation public directory.
- [x] AC-02: `public/index.html` renders `<clonerd-nav current="docs">` with fallback noscript header.
- [x] AC-03: Layout is adjusted with sticky sidebar beneath the global header.
- [x] AC-04: Documentation verification suite and governance pass with 0 errors and 0 warnings.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
