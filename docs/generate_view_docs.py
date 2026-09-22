#!/usr/bin/env python3
"""
Automated documentation generator and validator for Clonerd views, menu, and CQRS actions.
Delegates to docs/compiler/pipeline.py implementing the canonical 3-stage compiler:
  Stage 1: code2dsl / data2dsl with AutoGrammar validation
  Stage 2: dsl2md translation with Mermaid diagrams
  Stage 3: md2html compiler to public/views/
"""
import sys
from pathlib import Path

# Ensure compiler package is importable
DOCS_DIR = Path(__file__).resolve().parent
if str(DOCS_DIR) not in sys.path:
    sys.path.insert(0, str(DOCS_DIR))

from compiler.pipeline import main

if __name__ == "__main__":
    sys.exit(main())
