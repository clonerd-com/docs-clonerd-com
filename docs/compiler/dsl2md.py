"""
dsl2md translator:
Translates intermediate Semcod View-Logic DSL AST into human-readable Markdown documentation
enriched with Mermaid.js diagrams, CQRS tables, and frontmatter metadata.
"""
from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path
from typing import Any

from .autogrammar import ViewAST, ViewLogicDSLDocument
from .code2dsl import SURFACES, VIEWS_DEF

def generate_view_mermaid_flow(view: dict[str, Any]) -> str:
    surface = view["surface"]
    label = view["label"]
    actions = view["cqrs_commands"]
    action_nodes = "\n".join([f'        A_{i}["{a["action"]}<br/><small>{a["desc"]}</small>"]' for i, a in enumerate(actions)])
    action_edges = "\n".join([f'        V --> A_{i}' for i, a in enumerate(actions)])
    return f"""flowchart TD
    subgraph S["Kontekst: {surface.upper()}"]
        V["Widok: {label}<br/><code>?view={view['id']}</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
{action_nodes}
    end
{action_edges}
"""

def generate_view_mermaid_state(view: dict[str, Any]) -> str:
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

def generate_view_mermaid_sequence(view: dict[str, Any]) -> str:
    first_cmd = view["cqrs_commands"][0]["action"] if view["cqrs_commands"] else "view.open"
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

def generate_markdown(view: dict[str, Any]) -> str:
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

    flow_diagram = generate_view_mermaid_flow(view)
    state_diagram = generate_view_mermaid_state(view)
    seq_diagram = generate_view_mermaid_sequence(view)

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

def generate_unified_index() -> str:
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


def compile_dsl_to_markdown(doc: ViewLogicDSLDocument) -> dict[str, str]:
    """Compiles DSL document into a dictionary of relative paths and their markdown contents."""
    outputs: dict[str, str] = {}
    
    # Unified index
    outputs["MENU_AND_ACTIONS.md"] = generate_unified_index()
    
    # Per-view markdown documents
    for v_id, v_ast in doc.views.items():
        v_dict = asdict(v_ast)
        v_dict["cqrs_commands"] = [
            {k: v for k, v in c.items() if v is not None and (k != "params" or v)}
            for c in v_dict["cqrs_commands"]
        ]
        outputs[f"views/{v_id}.md"] = generate_markdown(v_dict)
        
    return outputs
