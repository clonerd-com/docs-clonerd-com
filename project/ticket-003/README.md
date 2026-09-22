# Ticket 003: data2dsl and code2dsl doc compiler pipeline

- **ID**: ticket-003
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-22

## Goal and scope

Implement an automated documentation compiler pipeline based on code/data to DSL extraction (code2dsl, data2dsl) with AutoGrammar and Semcod standards:
1. **code2dsl / data2dsl with AutoGrammar**: Extract declarative view logic, surfaces, state transitions, CQRS process URIs, and OpenAPI endpoints from code into a formal intermediate DSL AST (`semcod.view-logic.dsl/v1`).
2. **dsl2md translation**: Compile the intermediate DSL representation into human-readable Markdown documentation with YAML frontmatter metadata, command tables, and Mermaid.js diagrams.
3. **md2html compiler**: Render Markdown into interactive static HTML pages in `public/views/` for hosting on `docs.clonerd.com`.
4. **Validation & Zero Legacy Docs**: Pipeline `--check` mode verifies that codebase logic, intermediate DSL, Markdown docs, and HTML pages are 100% in sync with zero legacy drift.

## Acceptance criteria

- [x] AC-01: AutoGrammar schema and validator define the formal syntax for `semcod.view-logic.dsl/v1`.
- [x] AC-02: `code2dsl` extracts complete logic from code into the intermediate DSL representation with content digests.
- [x] AC-03: `dsl2md` translates the DSL into human-readable Markdown documentation and Mermaid diagrams.
- [x] AC-04: `md2html` compiles Markdown into responsive HTML with interactive Mermaid.js.
- [x] AC-05: Passes governance check and `--check` verification without errors.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
