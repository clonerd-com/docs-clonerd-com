---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "hosts",
  "label": "Hosty i Maszyny",
  "surface": "work",
  "entity": "host",
  "uri": "proc://clonerd.com/ui/hosts/v1",
  "urn": "urn:clonerd:code:js:views:hosts",
  "route_pattern": "/?view=hosts&tab={cards|table|add|edit}&item={id}&surface=work",
  "roles": [
    "admin",
    "team"
  ],
  "cqrs_commands": [
    {
      "action": "address.set",
      "uri": "proc://clonerd.dev/cmd/address/set/v1",
      "urn": "urn:clonerd:code:js:actions:hosts#setAddress",
      "desc": "Automatyczne uzupełnienie adresu hosta na podstawie wykrytego węzła"
    },
    {
      "action": "twin.open",
      "uri": "proc://clonerd.dev/cmd/twin/open/v1",
      "urn": "urn:clonerd:code:js:actions:platform#openTwin",
      "desc": "Otwarcie interaktywnego pulpitu noVNC i kontrolera Prepanel"
    },
    {
      "action": "twin.heal",
      "uri": "proc://clonerd.dev/cmd/twin/heal/v1",
      "urn": "urn:clonerd:code:js:actions:platform#healTwin",
      "desc": "Autonomiczna naprawa geometrii okien EWMH i sesji X11"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/hosts/{id}/twin",
      "desc": "Status sesji Digital Twin na maszynie"
    },
    {
      "method": "POST",
      "path": "/api/hosts/{id}/twin/action",
      "desc": "Wywołanie akcji kontrolera maszyny"
    }
  ]
}
---

# Hosty i Maszyny (`view=hosts`)

> **Kontekst roboczy (Surface):** `WORK`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/hosts/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:hosts`  
> **Wzorzec adresu URL:** `/?view=hosts&tab={cards|table|add|edit}&item={id}&surface=work`  
> **Dozwolone role:** `admin`, `team`

---

## 1. Cel i przeznaczenie widoku

Zarządzanie infrastrukturą wykonawczą: lokalne stacje robocze, zdalne serwery VPS oraz dedykowane maszyny z GPU (np. pc-nvidia) ze zintegrowanym podglądem sesji noVNC.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: WORK"]
        V["Widok: Hosty i Maszyny<br/><code>?view=hosts</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["address.set<br/><small>Automatyczne uzupełnienie adresu hosta na podstawie wykrytego węzła</small>"]
        A_1["twin.open<br/><small>Otwarcie interaktywnego pulpitu noVNC i kontrolera Prepanel</small>"]
        A_2["twin.heal<br/><small>Autonomiczna naprawa geometrii okien EWMH i sesji X11</small>"]
    end
        V --> A_0
        V --> A_1
        V --> A_2

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Hosty i Maszyny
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
    participant UI as Interfejs (Hosty i Maszyny)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [address.set]
    UI->>CQRS: dispatch('address.set', data)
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
| `address.set` | `proc://clonerd.dev/cmd/address/set/v1` | `urn:clonerd:code:js:actions:hosts#setAddress` | Automatyczne uzupełnienie adresu hosta na podstawie wykrytego węzła |
| `twin.open` | `proc://clonerd.dev/cmd/twin/open/v1` | `urn:clonerd:code:js:actions:platform#openTwin` | Otwarcie interaktywnego pulpitu noVNC i kontrolera Prepanel |
| `twin.heal` | `proc://clonerd.dev/cmd/twin/heal/v1` | `urn:clonerd:code:js:actions:platform#healTwin` | Autonomiczna naprawa geometrii okien EWMH i sesji X11 |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/hosts/{id}/twin` | Status sesji Digital Twin na maszynie |
| `POST` | `/api/hosts/{id}/twin/action` | Wywołanie akcji kontrolera maszyny |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=hosts&tab={cards|table|add|edit}&item={id}&surface=work` lub wybrać kontekst **WORK** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
