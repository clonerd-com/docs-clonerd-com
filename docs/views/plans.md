---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "plans",
  "label": "Plany wykonania (Planfile)",
  "surface": "manager",
  "entity": "plan",
  "uri": "proc://clonerd.com/ui/plans/v1",
  "urn": "urn:clonerd:code:js:views:plans",
  "route_pattern": "/?view=plans&tab={cards|table|plan}&item={id}&surface=manager",
  "roles": [
    "admin",
    "team",
    "billing"
  ],
  "cqrs_commands": [
    {
      "action": "plan.review",
      "uri": "proc://clonerd.dev/cmd/plan/review/v1",
      "urn": "urn:clonerd:code:js:actions:collection#reviewPlan",
      "desc": "Przejście do szczegółowego przeglądu diffa planu"
    },
    {
      "action": "planfile.load",
      "uri": "proc://clonerd.dev/cmd/planfile/load/v1",
      "urn": "urn:clonerd:code:js:actions:planfile#load",
      "desc": "Wczytanie zadań do wykonania ze sprintu"
    },
    {
      "action": "planfile.import",
      "uri": "proc://clonerd.dev/cmd/planfile/import/v1",
      "urn": "urn:clonerd:code:js:actions:planfile#import",
      "desc": "Konwersja ticketa na plan Clonerd do zatwierdzenia"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/plans",
      "desc": "Lista przygotowanych i wykonanych planów"
    },
    {
      "method": "POST",
      "path": "/api/plans",
      "desc": "Stworzenie nowego planu modyfikacji"
    },
    {
      "method": "POST",
      "path": "/api/plans/{id}/execute",
      "desc": "Zatwierdzenie i uruchomienie procedury planu"
    }
  ]
}
---

# Plany wykonania (Planfile) (`view=plans`)

> **Kontekst roboczy (Surface):** `MANAGER`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/plans/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:plans`  
> **Wzorzec adresu URL:** `/?view=plans&tab={cards|table|plan}&item={id}&surface=manager`  
> **Dozwolone role:** `admin`, `team`, `billing`

---

## 1. Cel i przeznaczenie widoku

Fundament bezpieczeństwa Clonerd (Plan-Approval Model). Każda zmiana stanu środowiska generuje plan audytowalny, który wymaga jawnego zatwierdzenia przed wykonaniem.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: MANAGER"]
        V["Widok: Plany wykonania (Planfile)<br/><code>?view=plans</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["plan.review<br/><small>Przejście do szczegółowego przeglądu diffa planu</small>"]
        A_1["planfile.load<br/><small>Wczytanie zadań do wykonania ze sprintu</small>"]
        A_2["planfile.import<br/><small>Konwersja ticketa na plan Clonerd do zatwierdzenia</small>"]
    end
        V --> A_0
        V --> A_1
        V --> A_2

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Draft : Intencja użytkownika
    Draft --> AwaitingApproval : Przygotuj plan (record.save)
    AwaitingApproval --> ReviewDiff : Podgląd zmian (?tab=plan)
    ReviewDiff --> Succeeded : Zatwierdź i wykonaj
    ReviewDiff --> Cancelled : Odrzuć plan
    Succeeded --> AuditRecord : Zapis do rejestru audytu
    Cancelled --> [*]
    AuditRecord --> [*]

```

### C. Sekwencja wywołania CQRS
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (Plany wykonania (Planfile))
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [plan.review]
    UI->>CQRS: dispatch('plan.review', data)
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
| `plan.review` | `proc://clonerd.dev/cmd/plan/review/v1` | `urn:clonerd:code:js:actions:collection#reviewPlan` | Przejście do szczegółowego przeglądu diffa planu |
| `planfile.load` | `proc://clonerd.dev/cmd/planfile/load/v1` | `urn:clonerd:code:js:actions:planfile#load` | Wczytanie zadań do wykonania ze sprintu |
| `planfile.import` | `proc://clonerd.dev/cmd/planfile/import/v1` | `urn:clonerd:code:js:actions:planfile#import` | Konwersja ticketa na plan Clonerd do zatwierdzenia |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/plans` | Lista przygotowanych i wykonanych planów |
| `POST` | `/api/plans` | Stworzenie nowego planu modyfikacji |
| `POST` | `/api/plans/{id}/execute` | Zatwierdzenie i uruchomienie procedury planu |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=plans&tab={cards|table|plan}&item={id}&surface=manager` lub wybrać kontekst **MANAGER** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
