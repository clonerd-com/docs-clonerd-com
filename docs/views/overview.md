---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "overview",
  "label": "Przegląd",
  "surface": "work",
  "entity": null,
  "uri": "proc://clonerd.com/ui/overview/v1",
  "urn": "urn:clonerd:code:js:views:overview",
  "route_pattern": "/?view=overview&surface=work",
  "roles": [
    "admin",
    "team",
    "billing"
  ],
  "cqrs_commands": [
    {
      "action": "view.open",
      "uri": "proc://clonerd.dev/cmd/view/open/v1",
      "urn": "urn:clonerd:code:js:actions:navigation#openView",
      "desc": "Przejście do wybranego widoku z zachowaniem kontekstu"
    },
    {
      "action": "mode.set",
      "uri": "proc://clonerd.dev/cmd/ui/mode/v1",
      "urn": "urn:clonerd:code:js:actions:navigation#setMode",
      "desc": "Przełączenie trybu działania (user, demo, auto)"
    },
    {
      "action": "chat.toggle",
      "uri": "proc://clonerd.dev/cmd/chat/toggle/v1",
      "urn": "urn:clonerd:code:js:actions:chat#toggleChat",
      "desc": "Otwarcie lub zwinięcie bocznego panelu asystenta / czatu"
    },
    {
      "action": "twin.open",
      "uri": "proc://clonerd.dev/cmd/twin/open/v1",
      "urn": "urn:clonerd:code:js:actions:platform#openTwin",
      "desc": "Uruchomienie sesji zdalnego pulpitu noVNC na hoście docelowym"
    },
    {
      "action": "device.scan",
      "uri": "proc://clonerd.dev/cmd/device/scan/v1",
      "urn": "urn:clonerd:code:js:actions:platform#scanDevice",
      "desc": "Skanowanie lokalnego środowiska w poszukiwaniu agentów, profili i MCP"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/records",
      "desc": "Pobranie listy konfiguracji kont i maszyn"
    },
    {
      "method": "GET",
      "path": "/api/discovery/scan",
      "desc": "Skanowanie kont AI, modeli i serwerów MCP"
    }
  ]
}
---

# Przegląd (`view=overview`)

> **Kontekst roboczy (Surface):** `WORK`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/overview/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:overview`  
> **Wzorzec adresu URL:** `/?view=overview&surface=work`  
> **Dozwolone role:** `admin`, `team`, `billing`

---

## 1. Cel i przeznaczenie widoku

Centralny pulpit operacyjny użytkownika. Prezentuje podsumowanie tożsamości cyfrowych (Digital Twins), status węzłów roboczych, aktywne sesje noVNC oraz skróty do inspekcji środowiska.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: WORK"]
        V["Widok: Przegląd<br/><code>?view=overview</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["view.open<br/><small>Przejście do wybranego widoku z zachowaniem kontekstu</small>"]
        A_1["mode.set<br/><small>Przełączenie trybu działania (user, demo, auto)</small>"]
        A_2["chat.toggle<br/><small>Otwarcie lub zwinięcie bocznego panelu asystenta / czatu</small>"]
        A_3["twin.open<br/><small>Uruchomienie sesji zdalnego pulpitu noVNC na hoście docelowym</small>"]
        A_4["device.scan<br/><small>Skanowanie lokalnego środowiska w poszukiwaniu agentów, profili i MCP</small>"]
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
    [*] --> Idle : Wejście do widoku Przegląd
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
    participant UI as Interfejs (Przegląd)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [view.open]
    UI->>CQRS: dispatch('view.open', data)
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
| `view.open` | `proc://clonerd.dev/cmd/view/open/v1` | `urn:clonerd:code:js:actions:navigation#openView` | Przejście do wybranego widoku z zachowaniem kontekstu |
| `mode.set` | `proc://clonerd.dev/cmd/ui/mode/v1` | `urn:clonerd:code:js:actions:navigation#setMode` | Przełączenie trybu działania (user, demo, auto) |
| `chat.toggle` | `proc://clonerd.dev/cmd/chat/toggle/v1` | `urn:clonerd:code:js:actions:chat#toggleChat` | Otwarcie lub zwinięcie bocznego panelu asystenta / czatu |
| `twin.open` | `proc://clonerd.dev/cmd/twin/open/v1` | `urn:clonerd:code:js:actions:platform#openTwin` | Uruchomienie sesji zdalnego pulpitu noVNC na hoście docelowym |
| `device.scan` | `proc://clonerd.dev/cmd/device/scan/v1` | `urn:clonerd:code:js:actions:platform#scanDevice` | Skanowanie lokalnego środowiska w poszukiwaniu agentów, profili i MCP |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/records` | Pobranie listy konfiguracji kont i maszyn |
| `GET` | `/api/discovery/scan` | Skanowanie kont AI, modeli i serwerów MCP |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=overview&surface=work` lub wybrać kontekst **WORK** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
