"""
proc2md compiler:
Generates standalone process URI (proc://) documentation from Semcod View-Logic DSL.
Provides full architectural specifications, URN mappings, security roles,
Planfile compliance, and Mermaid sequence diagrams for every system process.
"""
from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import asdict
from typing import Any

from .autogrammar import ViewLogicDSLDocument
from .code2dsl import VIEWS_DEF, SURFACES


def uri_to_slug(uri: str) -> str:
    """Converts a process URI into a URL/anchor-friendly slug."""
    clean = re.sub(r"[^a-zA-Z0-9]+", "-", uri.strip()).strip("-").lower()
    return clean


def generate_process_mermaid_sequence(action: str, uri: str, urn: str, view_names: str) -> str:
    is_mutation = any(kw in action for kw in ("save", "delete", "add", "edit", "heal", "push", "resolve", "set", "install", "approve"))
    
    if is_mutation:
        return f"""sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs ({view_names})
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [{action}]
    UI->>CQRS: dispatch('{action}', payload)
    Note over CQRS: Proces: {uri}
    CQRS->>Plan: Utwórz formalny plan zmiany ({urn})
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)
"""
    else:
        return f"""sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs ({view_names})
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [{action}]
    UI->>CQRS: dispatch('{action}', query)
    Note over CQRS: Proces: {uri}
    CQRS->>Runtime: Wywołanie procedury ({urn})
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników
"""


def extract_processes_catalog(doc: ViewLogicDSLDocument | None = None) -> list[dict[str, Any]]:
    """Extracts aggregated process information across all views."""
    proc_map: dict[str, dict[str, Any]] = defaultdict(
        lambda: {
            "uri": "",
            "actions": set(),
            "urns": set(),
            "descs": set(),
            "forms": set(),
            "params": set(),
            "views": [],
            "surfaces": set(),
            "roles": set(),
        }
    )

    for v in VIEWS_DEF:
        vid = v["id"]
        surface = v["surface"]
        roles = v.get("roles", ["any"])
        for c in v.get("cqrs_commands", []):
            uri = c["uri"]
            entry = proc_map[uri]
            entry["uri"] = uri
            entry["actions"].add(c["action"])
            entry["urns"].add(c["urn"])
            entry["descs"].add(c["desc"])
            if c.get("form"):
                entry["forms"].add(c["form"])
            for p in c.get("params", []):
                entry["params"].add(p)
            entry["views"].append({"id": vid, "label": v["label"], "surface": surface})
            entry["surfaces"].add(surface)
            for r in roles:
                entry["roles"].add(r)

    results = []
    for uri in sorted(proc_map.keys()):
        raw = proc_map[uri]
        action_main = sorted(raw["actions"])[0]
        urn_main = sorted(raw["urns"])[0]
        desc_main = " / ".join(sorted(raw["descs"]))
        slug = uri_to_slug(uri)
        results.append({
            "uri": uri,
            "slug": slug,
            "action": action_main,
            "actions": sorted(raw["actions"]),
            "urn": urn_main,
            "urns": sorted(raw["urns"]),
            "desc": desc_main,
            "forms": sorted(raw["forms"]),
            "params": sorted(raw["params"]),
            "views": raw["views"],
            "surfaces": sorted(raw["surfaces"]),
            "roles": sorted(raw["roles"]),
        })
    return results


def generate_processes_markdown(processes: list[dict[str, Any]]) -> str:
    """Generates comprehensive Markdown documentation for all system processes."""
    # 1. Summary table
    table_rows = []
    for p in processes:
        views_links = ", ".join([f"[`{v['id']}`](views/{v['id']}.md)" for v in p["views"]])
        surfaces_str = ", ".join([f"`{s.upper()}`" for s in p["surfaces"]])
        table_rows.append(
            f"| [`{p['action']}`](#{p['slug']}) | `{p['uri']}` | `{p['urn']}` | {views_links} | {surfaces_str} |"
        )
    table_text = "\n".join(table_rows)

    # 2. Detailed sections per process
    sections = []
    for p in processes:
        views_list_str = ", ".join([f"**{v['label']}** ([`view={v['id']}`](views/{v['id']}.md))" for v in p["views"]])
        surfaces_badges = " ".join([f"`{s.upper()}`" for s in p["surfaces"]])
        roles_str = ", ".join([f"`{r}`" for r in p["roles"]]) if p["roles"] else "`any`"
        params_str = ", ".join([f"`{param}`" for param in p["params"]]) if p["params"] else "_Brak dedykowanych parametrów url_"
        form_str = f"`{p['forms'][0]}`" if p['forms'] else "_Brak powiązanego formularza_"
        view_names = ", ".join([v["id"] for v in p["views"]])
        seq_diagram = generate_process_mermaid_sequence(p["action"], p["uri"], p["urn"], view_names)

        sections.append(f"""### <a id="{p['slug']}"></a> {p['action']} (`{p['uri']}`)

> **Procedura URI:** `{p['uri']}`  
> **Implementacja URN:** `{p['urn']}`  
> **Kontekst roboczy:** {surfaces_badges}  
> **Wymagane role:** {roles_str}  
> **Powiązane widoki:** {views_list_str}  

**Opis działania:**  
{p['desc']}

- **Formularz wejściowy:** {form_str}
- **Parametry:** {params_str}

#### Diagram sekwencji realizacji procedury
```mermaid
{seq_diagram}
```

---
""")

    sections_text = "\n".join(sections)

    return f"""# Katalog Procedur i Procesów Systemowych Clonerd (`proc://`)

Niniejszy dokument stanowi kompletny rejestr wszystkich **{len(processes)} procedur operacyjnych** platformy Clonerd.
Każda funkcja w systemie jest jednoznacznie identyfikowana przez kanoniczny **URI procesu** (`proc://...`) oraz powiązany **URN implementacji w kodzie** (`urn:clonerd:code:js:...`).

Gwarantuje to pełną identyfikowalność, sterowalność przez agentów AI w trybie **AUTO** oraz bezpieczeństwo zmian w oparciu o model **Planfile**.

---

## 1. Indeks Procedur i Akcji CQRS

| Akcja | URI Procesu | URN Kodu | Widoki | Kontekst |
|---|---|---|---|---|
{table_text}

---

## 2. Szczegółowe Karty Procedur i Procesów

{sections_text}

*Dokument wygenerowany automatycznie przez `docs/generate_view_docs.py` — weryfikowany w ramach `wellman check`.*
"""
