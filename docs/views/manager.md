---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "manager",
  "label": "Manager: Projekty i Tickety",
  "surface": "manager",
  "entity": null,
  "uri": "proc://clonerd.com/ui/manager/v1",
  "urn": "urn:clonerd:code:js:views:manager",
  "route_pattern": "/?view=manager&surface=manager",
  "roles": [
    "admin",
    "team"
  ],
  "cqrs_commands": [
    {
      "action": "planfile.load",
      "uri": "proc://clonerd.dev/cmd/planfile/load/v1",
      "urn": "urn:clonerd:code:js:actions:planfile#load",
      "desc": "Pobranie zadań ze sprintów GitHub / Jira / .planfile"
    },
    {
      "action": "mode.set",
      "uri": "proc://clonerd.dev/cmd/ui/mode/v1",
      "urn": "urn:clonerd:code:js:actions:navigation#setMode",
      "desc": "Uruchomienie autonomicznego trybu AUTO raportującego na tablicy"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/projects",
      "desc": "Projekty powiązane z zadaniami i zespołami"
    },
    {
      "method": "GET",
      "path": "/api/planfile/tickets",
      "desc": "Zadania i zgłoszenia zintegrowane w sprintach"
    }
  ]
}
---

# Manager: Projekty i Tickety (`view=manager`)

> **Kontekst roboczy (Surface):** `MANAGER`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/manager/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:manager`  
> **Wzorzec adresu URL:** `/?view=manager&surface=manager`  
> **Dozwolone role:** `admin`, `team`

---

## 1. Cel i przeznaczenie widoku

Widok koordynacji prac i autonomicznego agenta. Zawiera tablicę zadań Kanban (Backlog, W toku, Review, Gotowe), konsolę poleceń agenta oraz zestawienie projektów i podłączonych konektorów.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: MANAGER"]
        V["Widok: Manager: Projekty i Tickety<br/><code>?view=manager</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["planfile.load<br/><small>Pobranie zadań ze sprintów GitHub / Jira / .planfile</small>"]
        A_1["mode.set<br/><small>Uruchomienie autonomicznego trybu AUTO raportującego na tablicy</small>"]
    end
        V --> A_0
        V --> A_1

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> KanbanBoard : Podgląd tablicy sprintu
    KanbanBoard --> Backlog : Zadanie zintegrowane
    Backlog --> InProgress : Rozpoczęcie prac (Agent / Dev)
    InProgress --> Review : Testy i weryfikacja
    Review --> Done : Zatwierdzenie i wdrożenie
    Done --> [*]

```

### C. Sekwencja wywołania CQRS
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (Manager: Projekty i Tickety)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [planfile.load]
    UI->>CQRS: dispatch('planfile.load', data)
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
| `planfile.load` | `proc://clonerd.dev/cmd/planfile/load/v1` | `urn:clonerd:code:js:actions:planfile#load` | Pobranie zadań ze sprintów GitHub / Jira / .planfile |
| `mode.set` | `proc://clonerd.dev/cmd/ui/mode/v1` | `urn:clonerd:code:js:actions:navigation#setMode` | Uruchomienie autonomicznego trybu AUTO raportującego na tablicy |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/projects` | Projekty powiązane z zadaniami i zespołami |
| `GET` | `/api/planfile/tickets` | Zadania i zgłoszenia zintegrowane w sprintach |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=manager&surface=manager` lub wybrać kontekst **MANAGER** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
