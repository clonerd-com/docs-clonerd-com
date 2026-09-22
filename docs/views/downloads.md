---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "downloads",
  "label": "Pobierz aplikację",
  "surface": "config",
  "entity": null,
  "uri": "proc://clonerd.com/ui/downloads/v1",
  "urn": "urn:clonerd:code:js:views:downloads",
  "route_pattern": "/?view=downloads&surface=config",
  "roles": [
    "admin",
    "team",
    "billing"
  ],
  "cqrs_commands": [
    {
      "action": "pwa.install",
      "uri": "proc://clonerd.dev/cmd/pwa/install/v1",
      "urn": "urn:clonerd:code:js:actions:platform#installPwa",
      "desc": "Monit instalacji aplikacji progresywnej (PWA) w systemie"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "https://get.clonerd.com",
      "desc": "Zewnętrzne repozytorium wydań i sum SHA256"
    }
  ]
}
---

# Pobierz aplikację (`view=downloads`)

> **Kontekst roboczy (Surface):** `CONFIG`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/downloads/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:downloads`  
> **Wzorzec adresu URL:** `/?view=downloads&surface=config`  
> **Dozwolone role:** `admin`, `team`, `billing`

---

## 1. Cel i przeznaczenie widoku

Dostęp do oficjalnych paczek binarnych Clonerd CLI i Desktop dla systemów Linux (deb/rpm/sh), macOS (dmg/brew) oraz Windows (msi/winget).

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: CONFIG"]
        V["Widok: Pobierz aplikację<br/><code>?view=downloads</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["pwa.install<br/><small>Monit instalacji aplikacji progresywnej (PWA) w systemie</small>"]
    end
        V --> A_0

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Pobierz aplikację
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
    participant UI as Interfejs (Pobierz aplikację)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [pwa.install]
    UI->>CQRS: dispatch('pwa.install', data)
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
| `pwa.install` | `proc://clonerd.dev/cmd/pwa/install/v1` | `urn:clonerd:code:js:actions:platform#installPwa` | Monit instalacji aplikacji progresywnej (PWA) w systemie |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `https://get.clonerd.com` | Zewnętrzne repozytorium wydań i sum SHA256 |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=downloads&surface=config` lub wybrać kontekst **CONFIG** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
