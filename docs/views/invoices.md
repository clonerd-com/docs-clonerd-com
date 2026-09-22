---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "invoices",
  "label": "Faktury",
  "surface": "billing",
  "entity": "invoice",
  "uri": "proc://clonerd.com/ui/invoices/v1",
  "urn": "urn:clonerd:code:js:views:invoices",
  "route_pattern": "/?view=invoices&surface=billing",
  "roles": [
    "admin",
    "billing"
  ],
  "cqrs_commands": [
    {
      "action": "platform.status-set",
      "uri": "proc://clonerd.dev/cmd/platform/status/v1",
      "urn": "urn:clonerd:code:js:actions:platform#setStatus",
      "desc": "Aktualizacja statusu księgowego faktury"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/invoices",
      "desc": "Zestawienie dokumentów księgowych"
    }
  ]
}
---

# Faktury (`view=invoices`)

> **Kontekst roboczy (Surface):** `BILLING`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/invoices/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:invoices`  
> **Wzorzec adresu URL:** `/?view=invoices&surface=billing`  
> **Dozwolone role:** `admin`, `billing`

---

## 1. Cel i przeznaczenie widoku

Rejestr faktur VAT wystawianych automatycznie za pośrednictwem wFirma i zgłaszanych do Krajowego Systemu e-Faktur (KSeF).

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: BILLING"]
        V["Widok: Faktury<br/><code>?view=invoices</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["platform.status-set<br/><small>Aktualizacja statusu księgowego faktury</small>"]
    end
        V --> A_0

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Faktury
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
    participant UI as Interfejs (Faktury)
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
| `platform.status-set` | `proc://clonerd.dev/cmd/platform/status/v1` | `urn:clonerd:code:js:actions:platform#setStatus` | Aktualizacja statusu księgowego faktury |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/invoices` | Zestawienie dokumentów księgowych |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=invoices&surface=billing` lub wybrać kontekst **BILLING** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
