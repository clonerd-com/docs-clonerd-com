"""
dsl2md translator:
Translates intermediate Semcod View-Logic DSL AST into human-readable Markdown documentation
enriched with Mermaid.js diagrams, CQRS tables, frontmatter metadata, and multi-language i18n support.
"""
from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path
from typing import Any

from .autogrammar import ViewAST, ViewLogicDSLDocument
from .code2dsl import SURFACES, VIEWS_DEF
from .i18n import DEFAULT_LOCALE, get_i18n, normalize_locale


def generate_view_mermaid_flow(view: dict[str, Any], locale: str = DEFAULT_LOCALE) -> str:
    norm_loc = normalize_locale(locale)
    i18n = get_i18n(norm_loc)
    surface = view["surface"]
    label = view["label"]
    actions = view["cqrs_commands"]
    action_nodes = "\n".join([f'        A_{i}["{a["action"]}<br/><small>{a["desc"]}</small>"]' for i, a in enumerate(actions)])
    action_edges = "\n".join([f'        V --> A_{i}' for i, a in enumerate(actions)])

    ctx_label = "Kontekst" if norm_loc == "pl" else i18n["surface_label"]
    view_label = "Widok" if norm_loc == "pl" else i18n["th_name"]
    actions_title = "Dostępne akcje i procedury CQRS" if norm_loc == "pl" else i18n["sec_cqrs"]

    return f"""flowchart TD
    subgraph S["{ctx_label}: {surface.upper()}"]
        V["{view_label}: {label}<br/><code>?view={view['id']}</code>"]
    end
    subgraph Actions["{actions_title}"]
{action_nodes}
    end
{action_edges}
"""


def generate_view_mermaid_state(view: dict[str, Any], locale: str = DEFAULT_LOCALE) -> str:
    # State transition semantics
    if view["id"] == "plans":
        return """stateDiagram-v2
    [*] --> Draft : Intencja użytkownika
    Draft --> AwaitingApproval : Przygotuj plan (record.save)
    AwaitingApproval --> ReviewDiff : Podgląd zmian (?tab=plan)
    ReviewDiff --> Succeeded : Zatwierdź i wykonaj
    ReviewDiff --> Cancelled : Odrzuć plan
    Succeeded --> AuditRecord : Zapis do rejestru audytu
    Cancelled --> [*]
    AuditRecord --> [*]
"""
    elif view["id"] == "accounts":
        return """stateDiagram-v2
    [*] --> ListCards : Otwarcie listy nerdów
    ListCards --> AddNerd : Kliknij Dodaj Nerda
    AddNerd --> FetchProjects : Pobierz projekty z API
    FetchProjects --> FillForm : Wybór projektu i usług
    FillForm --> PlanCreation : Przygotuj plan
    PlanCreation --> ApprovedRuntime : Zatwierdzenie planu
    ApprovedRuntime --> ActiveTwin : Nerd aktywny w środowisku
    ActiveTwin --> [*]
"""
    elif view["id"] == "manager":
        return """stateDiagram-v2
    [*] --> KanbanBoard : Podgląd tablicy sprintu
    KanbanBoard --> Backlog : Zadanie zintegrowane
    Backlog --> InProgress : Rozpoczęcie prac (Agent / Dev)
    InProgress --> Review : Testy i weryfikacja
    Review --> Done : Zatwierdzenie i wdrożenie
    Done --> [*]
"""
    else:
        return f"""stateDiagram-v2
    [*] --> Idle : Wejście do widoku {view['label']}
    Idle --> FormOrFilter : Interakcja z kontrolkami
    FormOrFilter --> CQRSCommand : Wywołanie akcji
    CQRSCommand --> StateUpdated : Aktualizacja stanu i API
    StateUpdated --> Idle : Odświeżenie widoku
"""


def generate_view_mermaid_sequence(view: dict[str, Any], locale: str = DEFAULT_LOCALE) -> str:
    norm_loc = normalize_locale(locale)
    first_cmd = view["cqrs_commands"][0]["action"] if view["cqrs_commands"] else "view.open"

    if norm_loc == "pl":
        return f"""sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs ({view['label']})
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [{first_cmd}]
    UI->>CQRS: dispatch('{first_cmd}', data)
    CQRS->>API: Żądanie HTTP REST / RPC
    API->>DB: Mutacja / Odczyt stanu
    DB-->>API: Potwierdzenie zapisu
    API-->>CQRS: Wynik operacji + ślad zdarzenia
    CQRS-->>UI: Aktualizacja stanu (state)
    UI-->>U: Re-render widoku i powiadomienie (toast)
"""
    i18n = get_i18n(norm_loc)
    m = i18n["mermaid_labels"]
    return f"""sequenceDiagram
    autonumber
    actor U as {m['actor_user']}
    participant UI as Interfejs ({view['label']})
    participant CQRS as CQRS Dispatcher
    participant API as Backend API (:8891)
    participant DB as DB / Runtime

    U->>UI: Action [{first_cmd}]
    UI->>CQRS: dispatch('{first_cmd}', data)
    CQRS->>API: HTTP REST / RPC
    API->>DB: State Read / Mutation
    DB-->>API: OK
    API-->>CQRS: Result + Trace
    CQRS-->>UI: State Update
    UI-->>U: Re-render & Notification
"""


def generate_markdown(view: dict[str, Any], locale: str = DEFAULT_LOCALE) -> str:
    norm_loc = normalize_locale(locale)
    frontmatter = {
        "schema": "wellmanifest.view-doc/v1",
        "id": view["id"],
        "label": view["label"],
        "surface": view["surface"],
        "entity": view["entity"],
        "uri": f"proc://clonerd.com/ui/{view['id']}/v1",
        "urn": f"urn:clonerd:code:js:views:{view['id']}",
        "route_pattern": view["route_pattern"],
        "roles": view["roles"],
        "cqrs_commands": view["cqrs_commands"],
        "api_endpoints": view["api_endpoints"]
    }
    
    yaml_header = json.dumps(frontmatter, indent=2, ensure_ascii=False)
    
    actions_table = "\n".join([
        f"| `{a['action']}` | `{a['uri']}` | `{a['urn']}` | {a['desc']} |"
        for a in view["cqrs_commands"]
    ])
    
    api_table = "\n".join([
        f"| `{ep['method']}` | `{ep['path']}` | {ep['desc']} |"
        for ep in view["api_endpoints"]
    ])

    flow_diagram = generate_view_mermaid_flow(view, locale=norm_loc)
    state_diagram = generate_view_mermaid_state(view, locale=norm_loc)
    seq_diagram = generate_view_mermaid_sequence(view, locale=norm_loc)

    if norm_loc == "pl":
        return f"""---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{yaml_header}
---

# {view['label']} (`view={view['id']}`)

> **Kontekst roboczy (Surface):** `{view['surface'].upper()}`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/{view['id']}/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:{view['id']}`  
> **Wzorzec adresu URL:** `{view['route_pattern']}`  
> **Dozwolone role:** {', '.join([f'`{r}`' for r in view['roles']])}

---

## 1. Cel i przeznaczenie widoku

{view['description']}

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
{flow_diagram}
```

### B. Cykl życia i maszyna stanów
```mermaid
{state_diagram}
```

### C. Sekwencja wywołania CQRS
```mermaid
{seq_diagram}
```

---

## 3. Zarejestrowane polecenia CQRS (Akcje UI)

| Akcja (`data-action`) | Procedura URI (`proc://`) | URN w kodzie | Opis działania |
|---|---|---|---|
{actions_table}

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
{api_table}

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `{view['route_pattern']}` lub wybrać kontekst **{view['surface'].upper()}** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
"""

    i18n = get_i18n(norm_loc)
    return f"""---
# View metadata and process mapping in Clonerd system
{yaml_header}
---

# {view['label']} (`view={view['id']}`)

> **{i18n['view_context']}:** `{view['surface'].upper()}`  
> **{i18n['view_canonical_uri']}:** `proc://clonerd.com/ui/{view['id']}/v1`  
> **URN:** `urn:clonerd:code:js:views:{view['id']}`  
> **{i18n['view_route_pattern']}:** `{view['route_pattern']}`  
> **{i18n['view_roles']}:** {', '.join([f'`{r}`' for r in view['roles']])}

---

## {i18n['sec_purpose']}

{view['description']}

---

## {i18n['sec_flow']}
```mermaid
{flow_diagram}
```

## {i18n['sec_state']}
```mermaid
{state_diagram}
```

## {i18n['sec_sequence']}
```mermaid
{seq_diagram}
```

---

## {i18n['sec_cqrs']}

| {i18n['th_action']} | {i18n['th_proc_uri']} | {i18n['th_code_urn']} | {i18n['th_desc']} |
|---|---|---|---|
{actions_table}

---

## {i18n['sec_api']}

| {i18n['th_method']} | {i18n['th_path']} | {i18n['th_desc']} |
|---|---|---|
{api_table}

---

## {i18n['sec_plan_rule']}

{i18n['plan_rule_desc']}
"""


def generate_unified_index(locale: str = DEFAULT_LOCALE) -> str:
    norm_loc = normalize_locale(locale)
    if norm_loc == "pl":
        sections = []
        for s_key, s_data in SURFACES.items():
            v_list = [v for v in VIEWS_DEF if v["id"] in s_data["views"]]
            cards = "\n".join([
                f"- **[{v['label']}](./views/{v['id']}.md)** (`view={v['id']}`): {v['description']}"
                for v in v_list
            ])
            sections.append(f"""### Kontekst: {s_data['title']}
{s_data['description']}

{cards}
""")

        sections_text = "\n".join(sections)
        return f"""# Zunifikowana Mapa Menu, Kontekstów i Akcji Clonerd

Dokumentacja referencyjna generowana automatycznie z kodu źródłowego i schematów katalogu platformy Clonerd.
Zapewnia pełną zgodność metadanych procesów (`proc://`), akcji CQRS i widoków aplikacji.

---

## 1. Topologia Kontekstów (Surfaces)

```mermaid
flowchart TD
    App["Clonerd Control App"]
    App --> W["WORK<br/><small>Operacje i Digital Twins</small>"]
    App --> M["MANAGER<br/><small>Zespoły, Projekty i Zadania</small>"]
    App --> B["ROZLICZENIA / BILLING<br/><small>Finanse, Faktury i KSeF</small>"]
    App --> C["ADMIN / CONFIG<br/><small>Synchronizacja i Ustawienia</small>"]

    W --> W1["overview (Przegląd)"]
    W --> W2["services (Usługi i Aplikacje)"]
    W --> W3["accounts (Moje nerdy)"]
    W --> W4["hosts (Hosty i Maszyny)"]
    W --> W5["devices (Urządzenia)"]

    M --> M1["manager (Projekty i Tickety)"]
    M --> M2["teams (Zespoły)"]
    M --> M3["connectors (Połączenia API)"]
    M --> M4["plans (Plany wykonania)"]
    M --> M5["audit (Audyt operacji)"]

    B --> B1["billing (Płatności)"]
    B --> B2["orders (Zamówienia)"]
    B --> B3["invoices (Faktury)"]
    B --> B4["payments (Karty)"]
    B --> B5["billing_address (Adres firmy)"]

    C --> C1["connectors (Konektory)"]
    C --> C2["sync (Synchronizacja)"]
    C --> C3["settings (Ustawienia)"]
    C --> C4["diagnostics (Ślad DSL)"]
    C --> C5["registry (Rejestr widoków)"]
    C --> C6["downloads (Pobieranie)"]
```

---

## 2. Wykaz Widoków według Kontekstów Roboczych

{sections_text}

---

## 3. Zasada Plan-Approval Model (Bezpieczeństwo zmian)

```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant Form as Edytor formularza
    participant Plan as Generator planu (makePlan)
    participant Review as Widok plans (tab=plan)
    participant Exec as Egzekutor (executePlan)

    U->>Form: Wprowadzenie zmian konfiguracji
    Form->>Plan: Przygotuj plan (record.save)
    Note over Plan: Zmiana NIE jest wdrażana od razu
    Plan-->>Review: Utworzenie Planu (awaiting_approval)
    Review-->>U: Prezentacja dokładnego diffa zmian
    U->>Exec: Kliknięcie: Zatwierdź i wykonaj plan
    Exec->>Exec: Wdrożenie w środowisku i wpis do audytu
    Exec-->>U: Potwierdzenie sukcesu (succeeded)
```

---

*Dokument wygenerowany automatycznie przez `docs/generate_view_docs.py` — weryfikowany w ramach `wellman check`.*
"""

    i18n = get_i18n(norm_loc)
    surfaces_data = i18n["surfaces"]
    sections = []
    for s_key, s_data in SURFACES.items():
        loc_s = surfaces_data.get(s_key, s_data)
        v_list = [v for v in VIEWS_DEF if v["id"] in s_data["views"]]
        cards = "\n".join([
            f"- **[{v['label']}](./views/{v['id']}.md)** (`view={v['id']}`): {v['description']}"
            for v in v_list
        ])
        sections.append(f"### {i18n['surface_label']}: {loc_s['title']}\n{loc_s['description']}\n\n{cards}\n")

    sections_text = "\n".join(sections)
    m = i18n["mermaid_labels"]
    return f"""# {i18n['menu_title']}

{i18n['menu_intro']}

---

## {i18n['sec_topology']}

```mermaid
flowchart TD
    App["{m['app']}"]
    App --> W["{m['work']}"]
    App --> M["{m['manager']}"]
    App --> B["{m['billing']}"]
    App --> C["{m['config']}"]

    W --> W1["overview"]
    W --> W2["services"]
    W --> W3["accounts"]
    W --> W4["hosts"]
    W --> W5["devices"]

    M --> M1["manager"]
    M --> M2["teams"]
    M --> M3["connectors"]
    M --> M4["plans"]
    M --> M5["audit"]

    B --> B1["billing"]
    B --> B2["orders"]
    B --> B3["invoices"]
    B --> B4["payments"]
    B --> B5["billing_address"]

    C --> C1["connectors"]
    C --> C2["sync"]
    C --> C3["settings"]
    C --> C4["diagnostics"]
    C --> C5["registry"]
    C --> C6["downloads"]
```

---

## {i18n['sec_views_by_surface']}

{sections_text}

---

## {i18n['sec_plan_approval']}

```mermaid
sequenceDiagram
    autonumber
    actor U as {m['actor_user']}
    participant Form as {m['participant_form']}
    participant Plan as {m['participant_plan']}
    participant Review as {m['participant_review']}
    participant Exec as {m['participant_exec']}

    U->>Form: {m['seq_step1']}
    Form->>Plan: {m['seq_step2']}
    Note over Plan: {m['seq_note']}
    Plan-->>Review: {m['seq_step3']}
    Review-->>U: {m['seq_step4']}
    U->>Exec: {m['seq_step5']}
    Exec->>Exec: {m['seq_step6']}
    Exec-->>U: {m['seq_step7']}
```

---

{i18n['footer_note']}
"""


def compile_dsl_to_markdown(doc: ViewLogicDSLDocument, locale: str = DEFAULT_LOCALE) -> dict[str, str]:
    """Compiles DSL document into a dictionary of relative paths and their markdown contents."""
    outputs: dict[str, str] = {}
    norm_loc = normalize_locale(locale)
    prefix = "" if norm_loc == "pl" else f"i18n/{norm_loc}/"

    # Unified index
    outputs[f"{prefix}MENU_AND_ACTIONS.md"] = generate_unified_index(locale=norm_loc)

    # Per-view markdown documents
    for v_id, v_ast in doc.views.items():
        v_dict = asdict(v_ast)
        v_dict["cqrs_commands"] = [
            {k: v for k, v in c.items() if v is not None and (k != "params" or v)}
            for c in v_dict["cqrs_commands"]
        ]
        outputs[f"{prefix}views/{v_id}.md"] = generate_markdown(v_dict, locale=norm_loc)

    return outputs
