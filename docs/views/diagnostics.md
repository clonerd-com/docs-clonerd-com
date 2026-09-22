---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "diagnostics",
  "label": "Ślad i odtwarzanie",
  "surface": "config",
  "entity": null,
  "uri": "proc://clonerd.com/ui/diagnostics/v1",
  "urn": "urn:clonerd:code:js:views:diagnostics",
  "route_pattern": "/?view=diagnostics&surface=config",
  "roles": [
    "admin"
  ],
  "cqrs_commands": [
    {
      "action": "replay",
      "uri": "proc://clonerd.dev/cmd/replay/start/v1",
      "urn": "urn:clonerd:code:js:actions:diagnostics#startReplay",
      "desc": "Załadowanie i odtworzenie śladu DSL w piaskownicy"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/diagnostics/trace",
      "desc": "Pobranie bieżącego śladu telemetrycznego"
    }
  ]
}
---

# Ślad i odtwarzanie (`view=diagnostics`)

> **Kontekst roboczy (Surface):** `CONFIG`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/diagnostics/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:diagnostics`  
> **Wzorzec adresu URL:** `/?view=diagnostics&surface=config`  
> **Dozwolone role:** `admin`

---

## 1. Cel i przeznaczenie widoku

Narzędzie inspekcji DSL, podglądu śladu wykonania (Trace Events) oraz deterministycznego odtwarzania sesji (Replay) klatka po klatce.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: CONFIG"]
        V["Widok: Ślad i odtwarzanie<br/><code>?view=diagnostics</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["replay<br/><small>Załadowanie i odtworzenie śladu DSL w piaskownicy</small>"]
    end
        V --> A_0

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Ślad i odtwarzanie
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
    participant UI as Interfejs (Ślad i odtwarzanie)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [replay]
    UI->>CQRS: dispatch('replay', data)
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
| `replay` | `proc://clonerd.dev/cmd/replay/start/v1` | `urn:clonerd:code:js:actions:diagnostics#startReplay` | Załadowanie i odtworzenie śladu DSL w piaskownicy |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/diagnostics/trace` | Pobranie bieżącego śladu telemetrycznego |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=diagnostics&surface=config` lub wybrać kontekst **CONFIG** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
