---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "accounts",
  "label": "Moje nerdy (Digital Twins)",
  "surface": "work",
  "entity": "account",
  "uri": "proc://clonerd.com/ui/accounts/v1",
  "urn": "urn:clonerd:code:js:views:accounts",
  "route_pattern": "/?view=accounts&tab={cards|table|add|edit}&item={id}&surface=work",
  "roles": [
    "admin",
    "team"
  ],
  "cqrs_commands": [
    {
      "action": "collection.tab",
      "uri": "proc://clonerd.dev/cmd/collection/tab/v1",
      "urn": "urn:clonerd:code:js:actions:collection#switchTab",
      "desc": "Przełączanie widoku między kafelkami, tabelą a dodawaniem"
    },
    {
      "action": "record.save",
      "uri": "proc://clonerd.dev/cmd/record/save/v1",
      "urn": "urn:clonerd:code:js:actions:collection#saveRecord",
      "desc": "Przygotowanie planu zapisu konfiguracji nerda (IaC)"
    },
    {
      "action": "record.delete",
      "uri": "proc://clonerd.dev/cmd/record/delete/v1",
      "urn": "urn:clonerd:code:js:actions:collection#deleteRecord",
      "desc": "Przygotowanie planu usunięcia tożsamości nerda"
    },
    {
      "action": "projects.fetch",
      "uri": "proc://clonerd.dev/cmd/projects/fetch/v1",
      "urn": "urn:clonerd:code:js:actions:projects#fetch",
      "desc": "Pobranie listy projektów z podłączonych integracji API"
    },
    {
      "action": "project.set",
      "uri": "proc://clonerd.dev/cmd/project/set/v1",
      "urn": "urn:clonerd:code:js:actions:projects#set",
      "desc": "Przypisanie wybranego projektu do formularza nerda"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/records",
      "desc": "Pobranie zarejestrowanych nerdów"
    },
    {
      "method": "POST",
      "path": "/api/plans",
      "desc": "Przygotowanie audytowalnego planu zmiany nerda"
    },
    {
      "method": "GET",
      "path": "/api/projects",
      "desc": "Lista projektów zintegrowanych z platformą"
    }
  ]
}
---

# Moje nerdy (Digital Twins) (`view=accounts`)

> **Kontekst roboczy (Surface):** `WORK`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/accounts/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:accounts`  
> **Wzorzec adresu URL:** `/?view=accounts&tab={cards|table|add|edit}&item={id}&surface=work`  
> **Dozwolone role:** `admin`, `team`

---

## 1. Cel i przeznaczenie widoku

Rejestr i konfigurator cyfrowych bliźniaków (Digital Twins). Pozwala na łączenie tożsamości przeglądarek, subskrypcji AI i narzędzi programistycznych w spójne profile przypisane do projektów i maszyn.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: WORK"]
        V["Widok: Moje nerdy (Digital Twins)<br/><code>?view=accounts</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["collection.tab<br/><small>Przełączanie widoku między kafelkami, tabelą a dodawaniem</small>"]
        A_1["record.save<br/><small>Przygotowanie planu zapisu konfiguracji nerda (IaC)</small>"]
        A_2["record.delete<br/><small>Przygotowanie planu usunięcia tożsamości nerda</small>"]
        A_3["projects.fetch<br/><small>Pobranie listy projektów z podłączonych integracji API</small>"]
        A_4["project.set<br/><small>Przypisanie wybranego projektu do formularza nerda</small>"]
    end
        V --> A_0
        V --> A_1
        V --> A_2
        V --> A_3
        V --> A_4

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> ListCards : Otwarcie listy nerdów
    ListCards --> AddNerd : Kliknij Dodaj Nerda
    AddNerd --> FetchProjects : Pobierz projekty z API
    FetchProjects --> FillForm : Wybór projektu i usług
    FillForm --> PlanCreation : Przygotuj plan
    PlanCreation --> ApprovedRuntime : Zatwierdzenie planu
    ApprovedRuntime --> ActiveTwin : Nerd aktywny w środowisku
    ActiveTwin --> [*]

```

### C. Sekwencja wywołania CQRS
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (Moje nerdy (Digital Twins))
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [collection.tab]
    UI->>CQRS: dispatch('collection.tab', data)
    CQRS->>API: Żądanie HTTP REST / RPC
    API->>DB: Mutacja / Odczyt stanu
    DB-->>API: Potwierdzenie zapisu
    API-->>CQRS: Wynik operacji + ślad zdarzenia
    CQRS-->>UI: Aktualizacja stanu (state)
    UI-->>U: Re-render widoku i powiadomienie (toast)

```

---

## 3. Zarejestrowane polecenia CQRS (Akcje UI)

| Akcja (`data-action`) | Procedura URI (`proc://`) | URN w kodzie | Opis działania |
|---|---|---|---|
| `collection.tab` | `proc://clonerd.dev/cmd/collection/tab/v1` | `urn:clonerd:code:js:actions:collection#switchTab` | Przełączanie widoku między kafelkami, tabelą a dodawaniem |
| `record.save` | `proc://clonerd.dev/cmd/record/save/v1` | `urn:clonerd:code:js:actions:collection#saveRecord` | Przygotowanie planu zapisu konfiguracji nerda (IaC) |
| `record.delete` | `proc://clonerd.dev/cmd/record/delete/v1` | `urn:clonerd:code:js:actions:collection#deleteRecord` | Przygotowanie planu usunięcia tożsamości nerda |
| `projects.fetch` | `proc://clonerd.dev/cmd/projects/fetch/v1` | `urn:clonerd:code:js:actions:projects#fetch` | Pobranie listy projektów z podłączonych integracji API |
| `project.set` | `proc://clonerd.dev/cmd/project/set/v1` | `urn:clonerd:code:js:actions:projects#set` | Przypisanie wybranego projektu do formularza nerda |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/records` | Pobranie zarejestrowanych nerdów |
| `POST` | `/api/plans` | Przygotowanie audytowalnego planu zmiany nerda |
| `GET` | `/api/projects` | Lista projektów zintegrowanych z platformą |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=accounts&tab={cards|table|add|edit}&item={id}&surface=work` lub wybrać kontekst **WORK** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
