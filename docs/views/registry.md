---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "registry",
  "label": "Rejestr widoków",
  "surface": "config",
  "entity": null,
  "uri": "proc://clonerd.com/ui/registry/v1",
  "urn": "urn:clonerd:code:js:views:registry",
  "route_pattern": "/?view=registry&surface=config",
  "roles": [
    "admin"
  ],
  "cqrs_commands": [
    {
      "action": "uri.open",
      "uri": "proc://clonerd.dev/cmd/uri/open/v1",
      "urn": "urn:clonerd:code:js:actions:navigation#openURI",
      "desc": "Rozwiązanie i uruchomienie widoku po kanonicznym URI"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/config",
      "desc": "Konfiguracja ról i wersji platformy"
    }
  ]
}
---

# Rejestr widoków (`view=registry`)

> **Kontekst roboczy (Surface):** `CONFIG`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/registry/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:registry`  
> **Wzorzec adresu URL:** `/?view=registry&surface=config`  
> **Dozwolone role:** `admin`

---

## 1. Cel i przeznaczenie widoku

Katalog schematów interfejsu użytkownika, encji katalogowych oraz odwzorowań procesów URI `proc://` na procedury systemowe.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: CONFIG"]
        V["Widok: Rejestr widoków<br/><code>?view=registry</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["uri.open<br/><small>Rozwiązanie i uruchomienie widoku po kanonicznym URI</small>"]
    end
        V --> A_0

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Rejestr widoków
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
    participant UI as Interfejs (Rejestr widoków)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [uri.open]
    UI->>CQRS: dispatch('uri.open', data)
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
| `uri.open` | `proc://clonerd.dev/cmd/uri/open/v1` | `urn:clonerd:code:js:actions:navigation#openURI` | Rozwiązanie i uruchomienie widoku po kanonicznym URI |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/config` | Konfiguracja ról i wersji platformy |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=registry&surface=config` lub wybrać kontekst **CONFIG** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
