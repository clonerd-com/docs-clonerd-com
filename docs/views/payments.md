---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{
  "schema": "wellmanifest.view-doc/v1",
  "id": "payments",
  "label": "Konfiguracja Płatności",
  "surface": "billing",
  "entity": "payment_config",
  "uri": "proc://clonerd.com/ui/payments/v1",
  "urn": "urn:clonerd:code:js:views:payments",
  "route_pattern": "/?view=payments&surface=billing",
  "roles": [
    "admin",
    "billing"
  ],
  "cqrs_commands": [
    {
      "action": "platform.delete",
      "uri": "proc://clonerd.dev/cmd/platform/delete/v1",
      "urn": "urn:clonerd:code:js:actions:platform#deletePayment",
      "desc": "Usunięcie zarejestrowanej karty"
    }
  ],
  "api_endpoints": [
    {
      "method": "GET",
      "path": "/api/payments",
      "desc": "Wykaz podłączonych metod płatności"
    }
  ]
}
---

# Konfiguracja Płatności (`view=payments`)

> **Kontekst roboczy (Surface):** `BILLING`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/payments/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:payments`  
> **Wzorzec adresu URL:** `/?view=payments&surface=billing`  
> **Dozwolone role:** `admin`, `billing`

---

## 1. Cel i przeznaczenie widoku

Bezpieczne zarządzanie instrumentami płatniczymi (karty z autoryzacją 3D Secure, polecenia zapłaty, metody zapasowe).

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
flowchart TD
    subgraph S["Kontekst: BILLING"]
        V["Widok: Konfiguracja Płatności<br/><code>?view=payments</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
        A_0["platform.delete<br/><small>Usunięcie zarejestrowanej karty</small>"]
    end
        V --> A_0

```

### B. Cykl życia i maszyna stanów
```mermaid
stateDiagram-v2
    [*] --> Idle : Wejście do widoku Konfiguracja Płatności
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
    participant UI as Interfejs (Konfiguracja Płatności)
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [platform.delete]
    UI->>CQRS: dispatch('platform.delete', data)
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
| `platform.delete` | `proc://clonerd.dev/cmd/platform/delete/v1` | `urn:clonerd:code:js:actions:platform#deletePayment` | Usunięcie zarejestrowanej karty |

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
| `GET` | `/api/payments` | Wykaz podłączonych metod płatności |

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `/?view=payments&surface=billing` lub wybrać kontekst **BILLING** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
