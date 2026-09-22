---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "orders",
  "label": "Zamówienia",
  "surface": "billing",
  "entity": "order",
  "uri": "proc://clonerd.com/ui/orders/v1",
  "urn": "urn:clonerd:code:js:views:orders",
  "route_pattern": "/?view=orders&surface=billing",
  "roles": [
    "admin",
    "billing"
  ],
  "cqrs_commands": [
    {
      "action": "platform.open",
      "uri": "proc://clonerd.dev/cmd/platform/open/v1",
      "urn": "urn:clonerd:code:js:actions:platform#openOrder",
      "desc": "Podgląd szczegółów pozycji zamówienia"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/orders",
      "desc": "Lista zamówień w systemie"
    }
  ]
}
---

# Zamówienia (`view=orders`)

> **Kontekst roboczy (Surface):** `BILLING`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/orders/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:orders`  
> **Wzorzec adresu URL:** `/?view=orders&surface=billing`  
> **Dozwolone role:** `admin`, `billing`

---

## 1. Cel i przeznaczenie widoku

Historia i status zamówień doładowań konta, licencji oraz pakietów godzin maszynowych GPU.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: BILLING"]
        V["Widok: Zamówienia<br/><code>?view=orders</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["platform.open<br/><small>Podgląd szczegółów pozycji zamówienia</small>"]
    end
        V --> A_0

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Zamówienia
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
    participant UI as Interfejs (Zamówienia)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [platform.open]
    UI->>CQRS: dispatch('platform.open', data)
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
| `platform.open` | `proc://clonerd.dev/cmd/platform/open/v1` | `urn:clonerd:code:js:actions:platform#openOrder` | Podgląd szczegółów pozycji zamówienia |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/orders` | Lista zamówień w systemie |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=orders&surface=billing` lub wybrać kontekst **BILLING** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
