# Ticket 004: multi-language i18n support in doc compiler for pl de da ru en

- **ID**: ticket-004
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-22

## Goal and scope

Extend the documentation compiler pipeline (`code2dsl` -> `autogrammar` -> `dsl2md` -> `md2html`) with multi-language internationalization (i18n):
1. **Locale dictionary architecture**: Provide dictionary-driven terminology translation for Polish (`pl`), German (`de`), Danish (`da`/`dn`), Russian (`ru`), and English (`en`).
2. **Locale-aware `dsl2md` translation**: Support compiling the intermediate Semcod View-Logic DSL AST into target languages with localized labels, headers, and Mermaid diagram annotations.
3. **Multi-locale output management**: Emit localized views and menus under `docs/i18n/{lang}/` while preserving canonical root documentation.
4. **Validation and governance**: Ensure `--check` verification and governance gates pass with 0 errors.

## Acceptance criteria

- [x] AC-01: Locale dictionary module (`docs/compiler/i18n.py` and JSON dictionaries) supports `pl`, `de`, `da`, `ru`, `en`.
- [x] AC-02: `dsl2md` translates DSL AST into any supported locale without altering underlying logic/URIs.
- [x] AC-03: CLI supports `--lang` / `--langs` flags to compile specific or all languages.
- [x] AC-04: Existing root documentation remains 100% stable with zero drift under `--check`.
- [x] AC-05: Passes `./project/governance-check.sh` with 0 errors and 0 warnings.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
