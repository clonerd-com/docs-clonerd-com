# Ticket 025: Update realization plan with completed operational tasks and audit results

- **ID**: ticket-025
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-26

## Goal and scope

Zaktualizowanie planu realizacji (`docs/PLAN_REALIZACJI.md`) w oparciu o stan wdrożonych komponentów:
- Obszar 1: Bastion 8888, remote updater SSH (`cluster/scripts/update-node-remote.sh`), urirun-mail (`cluster/scripts/notify-urirun-email.py`), Koru autonomiczny cykl 180s i 100/100 testów w `cluster`.
- Obszar 2: Uzupełnienie testów backendu (`tests/test_schemas_and_models.py`), testy komponentów frontendu DOM (`tests/test_frontend_components.mjs`), generator biletów Koru (`scripts/koru_test_gap_analyzer.py`).
- Obszar 3: Relacyjna persystencja incydentów (`server/db.py`, `server/status.py`), endpointy `/status/incidents`, strumień SSE `/status/stream` (`tests/test_status_incidents.py`).
- Obszar 4: Audyt zgodności licencyjnej standardu `wellmanifest/license` we wszystkich 39 repozytoriach ekosystemu (100% PASS w `scripts/audit_license_compliance.py`).
- Obszar 5: Obfuskacja AST JavaScript (`scripts/obfuscate_frontend.py`) i weryfikacja integralności SRI (`tests/test_sri_and_csp.py`).

## Acceptance criteria

- [x] AC-01: Oznaczono ukończone zadania w sekcjach szczegółowych `docs/PLAN_REALIZACJI.md`.
- [x] AC-02: Zaktualizowano tabelę macierzy przypisania zadań z kolumną statusów realizacji.
- [x] AC-03: Weryfikacja spójności `./project/governance-check.sh` zwraca `GOV-PASS`.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
