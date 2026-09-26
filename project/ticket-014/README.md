# Ticket 014: Add testing audit self-improvement loop and critical attack survival architecture

- **ID**: ticket-014
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-26

## Goal and scope

Opracowanie audytu pokrycia testowego, metod ekstrakcji danych z logów/sond syntetycznych do tworzenia ticketów dla autonomicznego agenta Koru (Self-Improvement Loop) oraz specyfikacji architektury przetrwania w trybie Critical ze sterowanym podziałem ruchu (Traffic Shifting) odcinającym wektory atakujące od autentycznych użytkowników.

## Acceptance criteria

- [x] AC-01: Dodano audyt pokrycia testowego i specyfikację pętli Koru Self-Improvement (`docs/ARCHITECTURE/SELF_IMPROVEMENT_AND_TEST_HARVESTING.md`).
- [x] AC-02: Dodano architekturę przetrwania w trybie Critical i separacji ruchu Traffic Shifter (`docs/ARCHITECTURE/CRITICAL_ATTACK_SURVIVAL_AND_TRAFFIC_SHIFTING.md`).
- [x] AC-03: Zaktualizowano centralny indeks katalogu dokumentacji (`docs/README.md`).
- [x] AC-04: Pozytywna weryfikacja governance check standardu wellmanifest/docs.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
