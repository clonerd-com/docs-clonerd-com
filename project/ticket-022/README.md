# Ticket 022: Update central documentation catalog and production zero-trust architecture

- **ID**: ticket-022
- **Owner**: human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-26

## Goal and scope

Zaktualizowanie centralnego katalogu dokumentacji Clonerd (`docs/README.md`), dodanie specyfikacji wdrożenia produkcyjnego w Hiszpanii i asymetrycznego bastionu Zero-Trust (`docs/ARCHITECTURE/PRODUCTION_CLUSTER_DEPLOYMENT_AND_ZERO_TRUST.md`), aktualizacja `docs/ROADMAP.md` oraz odświeżenie portalu publicznego `public/index.html`.

## Acceptance criteria

- [x] AC-01: Utworzono specyfikację `docs/ARCHITECTURE/PRODUCTION_CLUSTER_DEPLOYMENT_AND_ZERO_TRUST.md` w standardzie wellmanifest v2.
- [x] AC-02: Zaktualizowano indeks centralny `docs/README.md` oraz plan `docs/ROADMAP.md`.
- [x] AC-03: Zaktualizowano stronę główną `public/index.html` o odnośniki i karty nawigacyjne do nowych specyfikacji.
- [x] AC-04: Pozytywny wynik walidacji `./project/governance-check.sh` (`GOV-PASS`).

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
