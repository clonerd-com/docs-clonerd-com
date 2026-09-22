---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "billing_address",
  "label": "Adres rozliczeniowy",
  "surface": "billing",
  "entity": "billing_address",
  "uri": "proc://clonerd.com/ui/billing_address/v1",
  "urn": "urn:clonerd:code:js:views:billing_address",
  "route_pattern": "/?view=billing_address&surface=billing",
  "roles": [
    "admin",
    "billing"
  ],
  "cqrs_commands": [
    {
      "action": "platform.edit",
      "uri": "proc://clonerd.dev/cmd/platform/edit/v1",
      "urn": "urn:clonerd:code:js:actions:platform#editAddress",
      "desc": "Edycja danych bilingowych podmiotu"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/billing-address",
      "desc": "Pobranie aktualnego adresu rozliczeniowego"
    }
  ]
}
---

# Adres rozliczeniowy (`view=billing_address`)

> **Kontekst roboczy (Surface):** `BILLING`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/billing_address/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:billing_address`  
> **Wzorzec adresu URL:** `/?view=billing_address&surface=billing`  
> **Dozwolone role:** `admin`, `billing`

---

## 1. Cel i przeznaczenie widoku

Dane firmy, NIP, adres rejestrowy i e-mail księgowy wykorzystywane do generowania faktur w KSeF.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: BILLING"]
        V["Widok: Adres rozliczeniowy<br/><code>?view=billing_address</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["platform.edit<br/><small>Edycja danych bilingowych podmiotu</small>"]
    end
        V --> A_0

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Adres rozliczeniowy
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
    participant UI as Interfejs (Adres rozliczeniowy)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [platform.edit]
    UI->>CQRS: dispatch('platform.edit', data)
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
| `platform.edit` | `proc://clonerd.dev/cmd/platform/edit/v1` | `urn:clonerd:code:js:actions:platform#editAddress` | Edycja danych bilingowych podmiotu |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/billing-address` | Pobranie aktualnego adresu rozliczeniowego |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=billing_address&surface=billing` lub wybrać kontekst **BILLING** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
