---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "services",
  "label": "Usługi i Aplikacje",
  "surface": "work",
  "entity": "service",
  "uri": "proc://clonerd.com/ui/services/v1",
  "urn": "urn:clonerd:code:js:views:services",
  "route_pattern": "/?view=services&surface=work",
  "roles": [
    "admin",
    "team",
    "billing"
  ],
  "cqrs_commands": [
    {
      "action": "service.ping",
      "uri": "proc://clonerd.dev/cmd/service/ping/v1",
      "urn": "urn:clonerd:code:js:actions:platform#pingService",
      "desc": "Sprawdzenie dostępności usługi i pomiar opóźnienia w czasie rzeczywistym"
    },
    {
      "action": "platform.open",
      "uri": "proc://clonerd.dev/cmd/platform/open/v1",
      "urn": "urn:clonerd:code:js:actions:platform#openDetails",
      "desc": "Szczegółowy podgląd parametrów i stanu integracji usługi"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/services",
      "desc": "Lista zainstalowanych i wykrytych usług"
    },
    {
      "method": "POST",
      "path": "/api/services/{id}/ping",
      "desc": "Diagnostyka stanu wybranej usługi"
    }
  ]
}
---

# Usługi i Aplikacje (`view=services`)

> **Kontekst roboczy (Surface):** `WORK`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/services/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:services`  
> **Wzorzec adresu URL:** `/?view=services&surface=work`  
> **Dozwolone role:** `admin`, `team`, `billing`

---

## 1. Cel i przeznaczenie widoku

Wykaz usług gotowych do sklonowania: serwery MCP (FileSystem, Git, Terminal), proxy LLM (Ollama, SubLLM), konta dostawców AI oraz aplikacje deweloperskie (Cursor, VS Code, przeglądarki).

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: WORK"]
        V["Widok: Usługi i Aplikacje<br/><code>?view=services</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["service.ping<br/><small>Sprawdzenie dostępności usługi i pomiar opóźnienia w czasie rzeczywistym</small>"]
        A_1["platform.open<br/><small>Szczegółowy podgląd parametrów i stanu integracji usługi</small>"]
    end
        V --> A_0
        V --> A_1

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Usługi i Aplikacje
    Idle --> FormOrFilter : Interakcja z kontrolkami
    FormOrFilter --> CQRSCommand : Wywołanie akcji
    CQRSCommand --> StateUpdated : Aktualizacja stanu i API
    StateUpdated --> Idle : Odświeżenie widoku

```

### C. Sekwencja wywołania CQRS
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (Usługi i Aplikacje)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [service.ping]
    UI->>CQRS: dispatch('service.ping', data)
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
| `service.ping` | `proc://clonerd.dev/cmd/service/ping/v1` | `urn:clonerd:code:js:actions:platform#pingService` | Sprawdzenie dostępności usługi i pomiar opóźnienia w czasie rzeczywistym |
| `platform.open` | `proc://clonerd.dev/cmd/platform/open/v1` | `urn:clonerd:code:js:actions:platform#openDetails` | Szczegółowy podgląd parametrów i stanu integracji usługi |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/services` | Lista zainstalowanych i wykrytych usług |
| `POST` | `/api/services/{id}/ping` | Diagnostyka stanu wybranej usługi |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=services&surface=work` lub wybrać kontekst **WORK** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
