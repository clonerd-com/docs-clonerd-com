---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "connectors",
  "label": "Połączenia API",
  "surface": "manager",
  "entity": "connector",
  "uri": "proc://clonerd.com/ui/connectors/v1",
  "urn": "urn:clonerd:code:js:views:connectors",
  "route_pattern": "/?view=connectors&tab={cards|table|add|edit}&item={id}&surface=manager",
  "roles": [
    "admin",
    "team"
  ],
  "cqrs_commands": [
    {
      "action": "platform.status-set",
      "uri": "proc://clonerd.dev/cmd/platform/status/v1",
      "urn": "urn:clonerd:code:js:actions:platform#setStatus",
      "desc": "Włączenie lub wyłączenie konektora API"
    },
    {
      "action": "platform.delete",
      "uri": "proc://clonerd.dev/cmd/platform/delete/v1",
      "urn": "urn:clonerd:code:js:actions:platform#deleteRecord",
      "desc": "Usunięcie zarejestrowanego połączenia"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/connectors",
      "desc": "Wykaz konektorów przypisanych do zespołów"
    },
    {
      "method": "POST",
      "path": "/api/connectors",
      "desc": "Zapis nowego bezpiecznego połączenia"
    }
  ]
}
---

# Połączenia API (`view=connectors`)

> **Kontekst roboczy (Surface):** `MANAGER`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/connectors/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:connectors`  
> **Wzorzec adresu URL:** `/?view=connectors&tab={cards|table|add|edit}&item={id}&surface=manager`  
> **Dozwolone role:** `admin`, `team`

---

## 1. Cel i przeznaczenie widoku

Rejestr i konfigurator połączeń z zewnętrznymi API AI (OpenAI, Anthropic, Gemini, Ollama, Cloudflare, Hetzner). Zapewnia szyfrowane przechowywanie kluczy i bezpieczną rotację.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: MANAGER"]
        V["Widok: Połączenia API<br/><code>?view=connectors</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["platform.status-set<br/><small>Włączenie lub wyłączenie konektora API</small>"]
        A_1["platform.delete<br/><small>Usunięcie zarejestrowanego połączenia</small>"]
    end
        V --> A_0
        V --> A_1

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Połączenia API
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
    participant UI as Interfejs (Połączenia API)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [platform.status-set]
    UI->>CQRS: dispatch('platform.status-set', data)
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
| `platform.status-set` | `proc://clonerd.dev/cmd/platform/status/v1` | `urn:clonerd:code:js:actions:platform#setStatus` | Włączenie lub wyłączenie konektora API |
| `platform.delete` | `proc://clonerd.dev/cmd/platform/delete/v1` | `urn:clonerd:code:js:actions:platform#deleteRecord` | Usunięcie zarejestrowanego połączenia |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/connectors` | Wykaz konektorów przypisanych do zespołów |
| `POST` | `/api/connectors` | Zapis nowego bezpiecznego połączenia |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=connectors&tab={cards|table|add|edit}&item={id}&surface=manager` lub wybrać kontekst **MANAGER** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
