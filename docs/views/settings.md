---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "settings",
  "label": "Ustawienia",
  "surface": "config",
  "entity": null,
  "uri": "proc://clonerd.com/ui/settings/v1",
  "urn": "urn:clonerd:code:js:views:settings",
  "route_pattern": "/?view=settings&surface=config",
  "roles": [
    "admin",
    "team",
    "billing"
  ],
  "cqrs_commands": [
    {
      "action": "theme.set",
      "uri": "proc://clonerd.dev/cmd/ui/theme/v1",
      "urn": "urn:clonerd:code:js:actions:navigation#setTheme",
      "desc": "Natychmiastowa zmiana palety barw interfejsu"
    },
    {
      "action": "layout.set",
      "uri": "proc://clonerd.dev/cmd/ui/layout/v1",
      "urn": "urn:clonerd:code:js:actions:navigation#setLayout",
      "desc": "Wybór sposobu organizacji ekranu (desktop / onepage)"
    },
    {
      "action": "preferences.save",
      "uri": "proc://clonerd.dev/cmd/preferences/save/v1",
      "urn": "urn:clonerd:code:js:actions:settings#savePrefs",
      "desc": "Trwały zapis preferencji na koncie użytkownika"
    },
    {
      "action": "auth.profile",
      "uri": "proc://clonerd.dev/cmd/auth/profile/v1",
      "urn": "urn:clonerd:code:js:actions:auth#updateProfile",
      "desc": "Zmiana wyświetlanej nazwy konta"
    },
    {
      "action": "auth.password",
      "uri": "proc://clonerd.dev/cmd/auth/password/v1",
      "urn": "urn:clonerd:code:js:actions:auth#changePassword",
      "desc": "Bezpieczna aktualizacja hasła do konta"
    }
  ],
  "api_endpoints": [
    {
      "method": "POST",
      "path": "/api/auth/profile",
      "desc": "Aktualizacja nazwy konta"
    },
    {
      "method": "POST",
      "path": "/api/auth/password",
      "desc": "Zmiana hasła użytkownika"
    }
  ]
}
---

# Ustawienia (`view=settings`)

> **Kontekst roboczy (Surface):** `CONFIG`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/settings/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:settings`  
> **Wzorzec adresu URL:** `/?view=settings&surface=config`  
> **Dozwolone role:** `admin`, `team`, `billing`

---

## 1. Cel i przeznaczenie widoku

Dostosowanie motywu (Dark, Light, Warm), układu (Desktop, Mobile, Chat), zarządzanie poświadczeniami logowania, zmiana hasła oraz status integracji runtime LLM Account Hub.

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: CONFIG"]
        V["Widok: Ustawienia<br/><code>?view=settings</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["theme.set<br/><small>Natychmiastowa zmiana palety barw interfejsu</small>"]
        A_1["layout.set<br/><small>Wybór sposobu organizacji ekranu (desktop / onepage)</small>"]
        A_2["preferences.save<br/><small>Trwały zapis preferencji na koncie użytkownika</small>"]
        A_3["auth.profile<br/><small>Zmiana wyświetlanej nazwy konta</small>"]
        A_4["auth.password<br/><small>Bezpieczna aktualizacja hasła do konta</small>"]
    end
        V --> A_0
        V --> A_1
        V --> A_2
        V --> A_3
        V --> A_4

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Ustawienia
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
    participant UI as Interfejs (Ustawienia)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [theme.set]
    UI->>CQRS: dispatch('theme.set', data)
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
| `theme.set` | `proc://clonerd.dev/cmd/ui/theme/v1` | `urn:clonerd:code:js:actions:navigation#setTheme` | Natychmiastowa zmiana palety barw interfejsu |
| `layout.set` | `proc://clonerd.dev/cmd/ui/layout/v1` | `urn:clonerd:code:js:actions:navigation#setLayout` | Wybór sposobu organizacji ekranu (desktop / onepage) |
| `preferences.save` | `proc://clonerd.dev/cmd/preferences/save/v1` | `urn:clonerd:code:js:actions:settings#savePrefs` | Trwały zapis preferencji na koncie użytkownika |
| `auth.profile` | `proc://clonerd.dev/cmd/auth/profile/v1` | `urn:clonerd:code:js:actions:auth#updateProfile` | Zmiana wyświetlanej nazwy konta |
| `auth.password` | `proc://clonerd.dev/cmd/auth/password/v1` | `urn:clonerd:code:js:actions:auth#changePassword` | Bezpieczna aktualizacja hasła do konta |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `POST` | `/api/auth/profile` | Aktualizacja nazwy konta |
| `POST` | `/api/auth/password` | Zmiana hasła użytkownika |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=settings&surface=config` lub wybrać kontekst **CONFIG** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
