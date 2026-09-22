---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "billing",
  "label": "Płatności i Rozliczenia",
  "surface": "billing",
  "entity": null,
  "uri": "proc://clonerd.com/ui/billing/v1",
  "urn": "urn:clonerd:code:js:views:billing",
  "route_pattern": "/?view=billing&surface=billing",
  "roles": [
    "admin",
    "billing"
  ],
  "cqrs_commands": [
    {
      "action": "view.open",
      "uri": "proc://clonerd.dev/cmd/view/open/v1",
      "urn": "urn:clonerd:code:js:actions:navigation#openView",
      "desc": "Przejście do modułów zamówień, faktur lub kart"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/billing/summary",
      "desc": "Zestawienie salda i rozliczeń"
    }
  ]
}
---

# Płatności i Rozliczenia (`view=billing`)

> **Kontekst roboczy (Surface):** `BILLING`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/billing/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:billing`  
> **Wzorzec adresu URL:** `/?view=billing&surface=billing`  
> **Dozwolone role:** `admin`, `billing`

---

## 1. Cel i przeznaczenie widoku

Podsumowanie planu subskrypcyjnego, miesięcznego zużycia transferu i tokenów, estymacji kosztów oraz statusu metod płatności.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: BILLING"]
        V["Widok: Płatności i Rozliczenia<br/><code>?view=billing</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["view.open<br/><small>Przejście do modułów zamówień, faktur lub kart</small>"]
    end
        V --> A_0

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Płatności i Rozliczenia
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
    participant UI as Interfejs (Płatności i Rozliczenia)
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
| `view.open` | `proc://clonerd.dev/cmd/view/open/v1` | `urn:clonerd:code:js:actions:navigation#openView` | Przejście do modułów zamówień, faktur lub kart |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/billing/summary` | Zestawienie salda i rozliczeń |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=billing&surface=billing` lub wybrać kontekst **BILLING** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
