---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "audit",
  "label": "Audyt operacji",
  "surface": "manager",
  "entity": "audit",
  "uri": "proc://clonerd.com/ui/audit/v1",
  "urn": "urn:clonerd:code:js:views:audit",
  "route_pattern": "/?view=audit&surface=manager",
  "roles": [
    "admin",
    "billing"
  ],
  "cqrs_commands": [
    {
      "action": "collection.detail",
      "uri": "proc://clonerd.dev/cmd/collection/detail/v1",
      "urn": "urn:clonerd:code:js:actions:collection#showDetail",
      "desc": "Wgląd w szczegółowe metadane zdarzenia audytowego"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/audit",
      "desc": "Kolejka chronologiczna zdarzeń audytowych"
    }
  ]
}
---

# Audyt operacji (`view=audit`)

> **Kontekst roboczy (Surface):** `MANAGER`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/audit/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:audit`  
> **Wzorzec adresu URL:** `/?view=audit&surface=manager`  
> **Dozwolone role:** `admin`, `billing`

---

## 1. Cel i przeznaczenie widoku

Niezmienny rejestr zdarzeń (Audit Log) zgodny ze standardem wellmanifest/logs. Rejestruje dokładny czas, tożsamość, rodzaj operacji i identyfikator zasobu.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: MANAGER"]
        V["Widok: Audyt operacji<br/><code>?view=audit</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["collection.detail<br/><small>Wgląd w szczegółowe metadane zdarzenia audytowego</small>"]
    end
        V --> A_0

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Audyt operacji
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
    participant UI as Interfejs (Audyt operacji)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [collection.detail]
    UI->>CQRS: dispatch('collection.detail', data)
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
| `collection.detail` | `proc://clonerd.dev/cmd/collection/detail/v1` | `urn:clonerd:code:js:actions:collection#showDetail` | Wgląd w szczegółowe metadane zdarzenia audytowego |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/audit` | Kolejka chronologiczna zdarzeń audytowych |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=audit&surface=manager` lub wybrać kontekst **MANAGER** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
