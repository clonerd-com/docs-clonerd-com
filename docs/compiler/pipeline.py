"""
Pipeline orchestrator for documentation compiler:
Stage 1 (code2dsl / data2dsl): Logic extraction into Semcod View-Logic DSL.
Stage 2 (autogrammar): Schema & AST validation.
Stage 3 (dsl2md): Human-readable Markdown & Mermaid diagram synthesis with i18n support.
Stage 4 (md2html): Optional static HTML rendering.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .autogrammar import canonical_json, validate_view_logic_dsl
from .code2dsl import extract_view_logic_dsl
from .dsl2md import compile_dsl_to_markdown
from .i18n import DEFAULT_LOCALE, SUPPORTED_LOCALES, normalize_locale
from .md2html import compile_dsl_to_html
from .proc2md import extract_processes_catalog, generate_processes_markdown


def run_pipeline(
    repo_root: Path,
    check_mode: bool = False,
    update_public: bool = False,
    locales: list[str] | None = None,
    dsl_output_rel: str = "docs/dsl/view-logic.dsl.json"
) -> int:
    active_locales = [normalize_locale(loc) for loc in (locales or [DEFAULT_LOCALE])]
    print("=== [DOC-COMPILER] Starting Multi-Stage Compilation Pipeline ===")
    print(f"   Target locales: {', '.join(active_locales)}")
    
    # Stage 1: code2dsl / data2dsl extraction
    print("-> [Stage 1: code2dsl] Extracting system logic into Semcod View-Logic DSL AST...")
    dsl_doc = extract_view_logic_dsl(repo_root)
    print(f"   Extracted {len(dsl_doc.surfaces)} surfaces, {len(dsl_doc.views)} views.")
    print(f"   Sources digest: {dsl_doc.sources_digest[:12]}... | DSL digest: {dsl_doc.dsl_digest[:12]}...")

    # Stage 2: autogrammar validation
    print("-> [Stage 2: autogrammar] Validating AST against Semcod Grammar Rules...")
    validation_errors = validate_view_logic_dsl(dsl_doc)
    if validation_errors:
        print("[ERROR] AutoGrammar validation failed:", file=sys.stderr)
        for err in validation_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print("   AutoGrammar check passed: 0 errors.")

    changes_needed = 0

    # Write / Check DSL artifact
    dsl_file = repo_root / dsl_output_rel
    dsl_file.parent.mkdir(parents=True, exist_ok=True)
    dsl_json_str = json.dumps(dsl_doc.to_dict(), indent=2, ensure_ascii=False) + "\n"

    if check_mode:
        if not dsl_file.exists() or dsl_file.read_text(encoding="utf-8") != dsl_json_str:
            changes_needed += 1
            print(f"   [CHECK FAIL] DSL out of date: {dsl_file}")
        else:
            print(f"   [CHECK OK] DSL up to date: {dsl_file}")
    else:
        dsl_file.write_text(dsl_json_str, encoding="utf-8")
        print(f"   Saved canonical DSL artifact: {dsl_file}")

    # Stage 3: dsl2md translation across active locales
    print("-> [Stage 3: dsl2md] Translating DSL AST to human-readable Markdown with Mermaid diagrams...")
    docs_dir = repo_root / "docs"
    total_md_files = 0

    for loc in active_locales:
        md_outputs = compile_dsl_to_markdown(dsl_doc, locale=loc)
        total_md_files += len(md_outputs)
        for rel_path, content in md_outputs.items():
            target_file = docs_dir / rel_path
            target_file.parent.mkdir(parents=True, exist_ok=True)
            if check_mode:
                if not target_file.exists() or target_file.read_text(encoding="utf-8") != content:
                    changes_needed += 1
                    print(f"   [CHECK FAIL] Markdown out of date: {target_file}")
            else:
                target_file.write_text(content, encoding="utf-8")
        print(f"   Processed {len(md_outputs)} Markdown documents for locale '{loc}'.")

    # Stage 3.5: proc2md process catalog generation
    print("-> [Stage 3.5: proc2md] Generating standalone Process URI documentation...")
    processes = extract_processes_catalog(dsl_doc)
    proc_md = generate_processes_markdown(processes)
    proc_file = docs_dir / "PROCESSES.md"
    if check_mode:
        if not proc_file.exists() or proc_file.read_text(encoding="utf-8") != proc_md:
            changes_needed += 1
            print(f"   [CHECK FAIL] Processes documentation out of date: {proc_file}")
        else:
            print(f"   [CHECK OK] Processes documentation up to date: {proc_file}")
    else:
        proc_file.write_text(proc_md, encoding="utf-8")
        print(f"   Compiled documentation for {len(processes)} process URIs into {proc_file}")

    # Stage 4: md2html compilation (optional/flagged)
    if update_public:
        print("-> [Stage 4: md2html] Rendering static HTML pages into public directory...")
        html_outputs = compile_dsl_to_html(dsl_doc)
        public_dir = repo_root / "public"
        for rel_path, content in html_outputs.items():
            target_file = public_dir / rel_path
            target_file.parent.mkdir(parents=True, exist_ok=True)
            if check_mode:
                if not target_file.exists() or target_file.read_text(encoding="utf-8") != content:
                    changes_needed += 1
                    print(f"   [CHECK FAIL] HTML out of date: {target_file}")
            else:
                target_file.write_text(content, encoding="utf-8")
        print(f"   Compiled {len(html_outputs)} HTML pages.")
    else:
        print("-> [Stage 4: md2html] Skipped HTML output (use --update-public to enable).")

    if check_mode:
        if changes_needed > 0:
            print(f"[CHECK SUMMARY] Documentation drift detected: {changes_needed} files differ.")
            return 1
        print("[CHECK SUMMARY] Zero drift detected. All documentation artifacts are strictly in sync!")
    else:
        print("=== [DOC-COMPILER] Compilation completed successfully! ===")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Clonerd View-Logic Documentation Compiler")
    parser.add_argument("--check", action="store_true", help="Dry-run check for documentation drift")
    parser.add_argument("--update-public", action="store_true", help="Also compile and write public HTML pages")
    parser.add_argument("--root", type=str, default=None, help="Repository root directory")
    parser.add_argument("--lang", type=str, default=None, help="Single target language (e.g. de, da, ru, pl, en)")
    parser.add_argument("--langs", type=str, default=None, help="Comma-separated list of target languages (e.g. pl,de,da,ru,en)")
    parser.add_argument("--all-langs", action="store_true", help="Compile all supported languages (pl, en, de, da, ru)")
    args = parser.parse_args()

    repo_root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parent.parent.parent

    if args.all_langs:
        locales = list(SUPPORTED_LOCALES)
    elif args.langs:
        locales = [x.strip() for x in args.langs.split(",") if x.strip()]
    elif args.lang:
        locales = [args.lang.strip()]
    else:
        locales = [DEFAULT_LOCALE]

    return run_pipeline(repo_root=repo_root, check_mode=args.check, update_public=args.update_public, locales=locales)


if __name__ == "__main__":
    sys.exit(main())
