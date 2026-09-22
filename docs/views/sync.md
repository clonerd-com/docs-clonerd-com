---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "sync",
  "label": "Synchronizacja",
  "surface": "config",
  "entity": null,
  "uri": "proc://clonerd.com/ui/sync/v1",
  "urn": "urn:clonerd:code:js:views:sync",
  "route_pattern": "/?view=sync&surface=config",
  "roles": [
    "admin"
  ],
  "cqrs_commands": [
    {
      "action": "sync.push",
      "uri": "proc://clonerd.dev/cmd/sync/push/v1",
      "urn": "urn:clonerd:code:js:actions:sync#pushChanges",
      "desc": "Wymuszenie wysyłki lokalnych zmian do chmury"
    },
    {
      "action": "sync.resolve",
      "uri": "proc://clonerd.dev/cmd/sync/resolve/v1",
      "urn": "urn:clonerd:code:js:actions:sync#resolveConflict",
      "desc": "Wybór wersji rozstrzygnięcia konfliktu (Local vs Remote)"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/sync/status",
      "desc": "Liczba oczekujących zdarzeń i konfliktów"
    },
    {
      "method": "POST",
      "path": "/api/sync/push",
      "desc": "Przesłanie partii zmian (SyncChange)"
    }
  ]
}
---

# Synchronizacja (`view=sync`)

> **Kontekst roboczy (Surface):** `CONFIG`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/sync/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:sync`  
> **Wzorzec adresu URL:** `/?view=sync&surface=config`  
> **Dozwolone role:** `admin`

---

## 1. Cel i przeznaczenie widoku

Status dwukierunkowej replikacji danych pomiędzy pamięcią przeglądarki, lokalnym demonem a rejestrem chmurowym z obsługą pracy offline.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: CONFIG"]
        V["Widok: Synchronizacja<br/><code>?view=sync</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["sync.push<br/><small>Wymuszenie wysyłki lokalnych zmian do chmury</small>"]
        A_1["sync.resolve<br/><small>Wybór wersji rozstrzygnięcia konfliktu (Local vs Remote)</small>"]
    end
        V --> A_0
        V --> A_1

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Synchronizacja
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
    participant UI as Interfejs (Synchronizacja)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [sync.push]
    UI->>CQRS: dispatch('sync.push', data)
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
| `sync.push` | `proc://clonerd.dev/cmd/sync/push/v1` | `urn:clonerd:code:js:actions:sync#pushChanges` | Wymuszenie wysyłki lokalnych zmian do chmury |
| `sync.resolve` | `proc://clonerd.dev/cmd/sync/resolve/v1` | `urn:clonerd:code:js:actions:sync#resolveConflict` | Wybór wersji rozstrzygnięcia konfliktu (Local vs Remote) |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/sync/status` | Liczba oczekujących zdarzeń i konfliktów |
| `POST` | `/api/sync/push` | Przesłanie partii zmian (SyncChange) |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=sync&surface=config` lub wybrać kontekst **CONFIG** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
