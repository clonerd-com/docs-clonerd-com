---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "teams",
  "label": "Zespoły",
  "surface": "manager",
  "entity": "team",
  "uri": "proc://clonerd.com/ui/teams/v1",
  "urn": "urn:clonerd:code:js:views:teams",
  "route_pattern": "/?view=teams&tab={cards|table|add|edit}&item={id}&surface=manager",
  "roles": [
    "admin",
    "billing"
  ],
  "cqrs_commands": [
    {
      "action": "platform.add",
      "uri": "proc://clonerd.dev/cmd/platform/add/v1",
      "urn": "urn:clonerd:code:js:actions:platform#addRecord",
      "desc": "Otwarcie formularza tworzenia nowego zespołu"
    },
    {
      "action": "platform.edit",
      "uri": "proc://clonerd.dev/cmd/platform/edit/v1",
      "urn": "urn:clonerd:code:js:actions:platform#editRecord",
      "desc": "Edycja nazwy i budżetu zespołu"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/teams",
      "desc": "Pobranie zespołów użytkownika"
    },
    {
      "method": "POST",
      "path": "/api/teams",
      "desc": "Utworzenie nowego zespołu"
    }
  ]
}
---

# Zespoły (`view=teams`)

> **Kontekst roboczy (Surface):** `MANAGER`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/teams/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:teams`  
> **Wzorzec adresu URL:** `/?view=teams&tab={cards|table|add|edit}&item={id}&surface=manager`  
> **Dozwolone role:** `admin`, `billing`

---

## 1. Cel i przeznaczenie widoku

Zarządzanie strukturą organizacyjną, budżetami miesięcznymi USD na zapytania LLM oraz członkami zespołu z rolami (Admin / Member).

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: MANAGER"]
        V["Widok: Zespoły<br/><code>?view=teams</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["platform.add<br/><small>Otwarcie formularza tworzenia nowego zespołu</small>"]
        A_1["platform.edit<br/><small>Edycja nazwy i budżetu zespołu</small>"]
    end
        V --> A_0
        V --> A_1

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Zespoły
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
    participant UI as Interfejs (Zespoły)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [platform.add]
    UI->>CQRS: dispatch('platform.add', data)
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
| `platform.add` | `proc://clonerd.dev/cmd/platform/add/v1` | `urn:clonerd:code:js:actions:platform#addRecord` | Otwarcie formularza tworzenia nowego zespołu |
| `platform.edit` | `proc://clonerd.dev/cmd/platform/edit/v1` | `urn:clonerd:code:js:actions:platform#editRecord` | Edycja nazwy i budżetu zespołu |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/teams` | Pobranie zespołów użytkownika |
| `POST` | `/api/teams` | Utworzenie nowego zespołu |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=teams&tab={cards|table|add|edit}&item={id}&surface=manager` lub wybrać kontekst **MANAGER** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
