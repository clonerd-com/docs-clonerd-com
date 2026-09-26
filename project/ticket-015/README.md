# Ticket 015: Update RFC 8628 device activation and pairing docs with dual engine and testql e2e specifications

- **ID**: ticket-015
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-26

## Goal and scope

Zaktualizowanie specyfikacji `docs/FEATURE/DEVICE_ACTIVATION.md` zgodnie ze standardem `wellmanifest/docs` (schemat `wellmanifest.docs/document/v2`) o szczegóły implementacyjne protokołu RFC 8628:
1. Polecenia CLI dla obu silników (Rust Native `twinerd` oraz Python `clonerd` z flagami `--reset` i `--insecure`).
2. Zasady normalizacji kodów urządzeń (wielkość liter i myślnik) w backendzie i formularzu Web UI.
3. Nowe zachowanie UI (automatyczne przejście do widoku kart urządzeń po zatwierdzeniu).
4. Procedura testowania E2E w standardzie TestQL OQL/TestTOON (`tests/e2e/device_pairing.testql.toon.yaml`).

## Acceptance criteria

- [x] AC-01: Dokument `docs/FEATURE/DEVICE_ACTIVATION.md` podniesiony do wersji 2 ze zaktualizowanym frontmatterem i metadanymi `evidence`.
- [x] AC-02: Dodano specyfikację poleceń dla silników `twinerd` i `clonerd` oraz flag `--reset`, `--insecure`, `--ca-cert`.
- [x] AC-03: Dodano opis normalizacji kodów `[A-Za-z0-9]{4}-?[A-Za-z0-9]{4}` oraz automatycznego przejścia `show('devices')`.
- [x] AC-04: Dodano opis weryfikacji E2E za pomocą TestQL i Playwright.
- [x] AC-05: Weryfikacja zgodności z `wellman check --standard wellmanifest/docs` i `./project/governance-check.sh` zakończona sukcesem.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
