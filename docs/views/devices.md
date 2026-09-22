---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "devices",
  "label": "Urządzenia",
  "surface": "work",
  "entity": "device",
  "uri": "proc://clonerd.com/ui/devices/v1",
  "urn": "urn:clonerd:code:js:views:devices",
  "route_pattern": "/?view=devices&surface=work",
  "roles": [
    "admin",
    "team"
  ],
  "cqrs_commands": [
    {
      "action": "pair-check.submit",
      "uri": "proc://clonerd.dev/cmd/pair/check/v1",
      "urn": "urn:clonerd:code:js:actions:auth#pairCheck",
      "desc": "Weryfikacja wprowadzonego kodu parowania nowego urządzenia"
    },
    {
      "action": "pair-approve.submit",
      "uri": "proc://clonerd.dev/cmd/pair/approve/v1",
      "urn": "urn:clonerd:code:js:actions:auth#pairApprove",
      "desc": "Zatwierdzenie dodania urządzenia do tożsamości użytkownika"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/devices",
      "desc": "Lista sparowanych urządzeń"
    },
    {
      "method": "POST",
      "path": "/api/devices/approve",
      "desc": "Autoryzacja urządzenia w sieci tożsamości"
    }
  ]
}
---

# Urządzenia (`view=devices`)

> **Kontekst roboczy (Surface):** `WORK`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/devices/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:devices`  
> **Wzorzec adresu URL:** `/?view=devices&surface=work`  
> **Dozwolone role:** `admin`, `team`

---

## 1. Cel i przeznaczenie widoku

Wykaz sparowanych komputerów i urządzeń użytkownika. Pozwala na bezpieczne łączenie fizycznych maszyn za pomocą jednorazowych kodów parowania (Pairing Codes).

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: WORK"]
        V["Widok: Urządzenia<br/><code>?view=devices</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["pair-check.submit<br/><small>Weryfikacja wprowadzonego kodu parowania nowego urządzenia</small>"]
        A_1["pair-approve.submit<br/><small>Zatwierdzenie dodania urządzenia do tożsamości użytkownika</small>"]
    end
        V --> A_0
        V --> A_1

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Urządzenia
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
    participant UI as Interfejs (Urządzenia)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [pair-check.submit]
    UI->>CQRS: dispatch('pair-check.submit', data)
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
| `pair-check.submit` | `proc://clonerd.dev/cmd/pair/check/v1` | `urn:clonerd:code:js:actions:auth#pairCheck` | Weryfikacja wprowadzonego kodu parowania nowego urządzenia |
| `pair-approve.submit` | `proc://clonerd.dev/cmd/pair/approve/v1` | `urn:clonerd:code:js:actions:auth#pairApprove` | Zatwierdzenie dodania urządzenia do tożsamości użytkownika |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/devices` | Lista sparowanych urządzeń |
| `POST` | `/api/devices/approve` | Autoryzacja urządzenia w sieci tożsamości |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=devices&surface=work` lub wybrać kontekst **WORK** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
