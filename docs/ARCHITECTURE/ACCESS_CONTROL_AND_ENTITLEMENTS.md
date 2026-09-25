---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "access_control_and_entitlements_architecture",
  "kind": "service",
  "version": 1,
  "title": "Architektura Kontroli Dostępu i Uprawnień Administracyjnych (DSL)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-25",
  "source_revision": "eb8b52b5f3d80c2581870c307f30ad0751c49bc4",
  "priority": "P2",
  "evidence": ["docs/dsl/entitlements-access.dsl.json"]
}
---

# Architektura Kontroli Dostępu i Uprawnień Administracyjnych (DSL)

<!-- docs:section summary -->
## Cel i rezultat

Opis architektury kontroli dostępu, podziału uprawnień oraz przepływu sesji pomiędzy subdomenami ekosystemu Clonerd (`user.clonerd.com`, `app.clonerd.com`, `admin.clonerd.com`, `pay.clonerd.com`) w oparciu o deklaratywną specyfikację DSL (`semcod.access-control.dsl/v1`). Zapewnia ścisłe bramkowanie płatnych funkcji administracyjnych, ochronę przed eskalacją uprawnień oraz transparentny paywall.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Koncepcja Wielodomenowa i Izolacja Danych

```mermaid
flowchart LR
    subgraph Publiczne / Półotwarte
        USER["user.clonerd.com<br/>(Profil, Sesje, Urządzenia)"]
        APP["app.clonerd.com<br/>(PWA Workspace, Digital Twins)"]
        PAY["pay.clonerd.com<br/>(Bramka Płatności & Subskrypcje)"]
    end

    subgraph Dostęp Warunkowy / Płatny
        ADMIN["admin.clonerd.com<br/>(Panel Administracji, Zespoły, Polityki API)"]
    end

    USER <--> APP
    USER -->|Wybór Planu| PAY
    PAY -->|Aktywacja Teams| ADMIN
    ADMIN -->|Konfiguracja Zespołów| APP
```

#### Podział odpowiedzialności domen:
1. **`user.clonerd.com`**: Centrala tożsamości użytkownika. Zarządzanie profilem, lista aktywnych urządzeń, historia rozliczeń, zmiana haseł i kluczy. Dostępna dla każdego zarejestrowanego użytkownika.
2. **`app.clonerd.com`**: Środowisko pracy bieżącej (PWA). Uruchamianie cyfrowych bliźniaków (Digital Twins), czat z autonomicznymi nerdami, edytory i podgląd noVNC.
3. **`admin.clonerd.com`**: Dedykowany panel administracji platformowej i zespołowej. Umożliwia zarządzanie członkami zespołu, alokację budżetów na modele LLM, delegowanie ról oraz definiowanie polityk bezpieczeństwa integracji zewnętrznych.
4. **`pay.clonerd.com`**: Bramka transakcyjna obsługująca płatności za subskrypcje komercyjne (m.in. Plan Teams).

### 2. Model Maszyny Stanów Uprawnień (DSL State Machine)

```mermaid
stateDiagram-v2
    [*] --> SoloFree: Rejestracja na user.clonerd.com
    
    state SoloFree {
        [*] --> DostępUserApp
        DostępUserApp: Dostęp do user.clonerd.com & app.clonerd.com
        BrakAdmin: Dostęp do admin.clonerd.com ZABLOKOWANY
    }

    SoloFree --> Checkout: Wybór planu Teams (pay.clonerd.com)
    
    state Checkout {
        TransakcjaDemo: Próba płatności Demo (is_demo=true)
        TransakcjaReal: Realna płatność (Przelewy24 / PayPal)
    }

    TransakcjaDemo --> SoloFree: Odrzucenie (brak przepływu środków)
    TransakcjaReal --> TeamFounder: Płatność zweryfikowana (status=completed)

    state TeamFounder {
        AdminEntitled: can_access_admin = True
        RoleOwner: Rola Founder / Owner w nowo utworzonym zespole
        AdminPanel: Pełny dostęp do admin.clonerd.com
        Delegacja: Możliwość dodawania członków (Team Members)
    }

    TeamFounder --> TeamMember: Zaproszenie nowego użytkownika
    state TeamMember {
        MemberAccess: Dostęp do zespołowych zasobów w app.clonerd.com
        NoAdmin: Brak dostępu do panelu admin.clonerd.com
    }

    TeamFounder --> SoloFree: Rezygnacja / Wygaśnięcie subskrypcji Teams
```

### 3. Sekwencja Uwierzytelniania, Płatności i Przelogowania (SSO)

```mermaid
sequenceDiagram
    autonumber
    actor Użytkownik as User / Founder
    participant UserDomain as user.clonerd.com
    participant PayDomain as pay.clonerd.com
    participant Backend as Clonerd API Engine
    participant AdminDomain as admin.clonerd.com

    Użytkownik->>UserDomain: Logowanie na konto
    UserDomain->>Backend: POST /api/auth/login
    Backend-->>UserDomain: Set-Cookie: clonerd_session (domain=.clonerd.com)
    
    Użytkownik->>AdminDomain: Próba wejścia na admin.clonerd.com
    AdminDomain->>Backend: check_admin_entitlements(user)
    Backend-->>AdminDomain: {can_access_admin: false, paywall_url: "pay.clonerd.com/checkout?plan=teams"}
    AdminDomain-->>Użytkownik: Przekierowanie do pay.clonerd.com (Paywall)

    Użytkownik->>PayDomain: Zakup planu Teams
    PayDomain->>Backend: POST /billing/invoices/pay (Status: completed)
    Backend->>Backend: Utworzenie zespołu (Użytkownik = role: 'owner')
    Backend-->>PayDomain: Płatność potwierdzona, aktywacja licencji Teams

    Użytkownik->>AdminDomain: Ponowne wejście na admin.clonerd.com
    AdminDomain->>Backend: check_admin_entitlements(user)
    Backend-->>AdminDomain: {can_access_admin: true, role: 'owner', managed_teams: [...]}
    AdminDomain-->>Użytkownik: Prezentacja konsoli administracyjnej
```

### 4. Zasada Założyciela: "Founder is First Admin"

* Użytkownik, który zakłada i opłaca zespół wieloosobowy, ponosi odpowiedzialność finansową za budżet tokenów i zasoby obliczeniowe.
* System automatycznie przypisuje mu rolę `owner` w bazie danych w tabeli `memberships`.
* Właściciel zespołu posiada wyłączne prawo do zarządzania członkami, budżetami i politykami integracji.

### 5. Granice Bezpieczeństwa Integracji Zewnętrznych

* **Bezpieczny zakres (Dozwolony dla Agenta)**: Odczyt i synchronizacja zadań/ticketów z tablic Kanban, zapis komentarzy.
* **Granica blokady**: Agenci AI w `app.clonerd.com` nie mogą generować tokenów dostępowych (np. GitHub PAT). Zmiana i rotacja kluczy wymaga sesji Właściciela w `admin.clonerd.com`.

### 6. Specyfikacja DSL

Deklaratywny plik [`docs/dsl/entitlements-access.dsl.json`](../dsl/entitlements-access.dsl.json) standaryzuje te reguły w sekcji `entitlement_policy`.

<!-- docs:section validation -->
## Weryfikacja

1. Walidacja pliku reguł DSL:
   ```bash
   python3 -c "import json; assert 'entitlement_policy' in json.load(open('docs/dsl/entitlements-access.dsl.json'))"
   ```
2. Test jednostkowy maszyny stanów:
   ```bash
   pytest tests/test_entitlements.py
   ```

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Przechwycenie sesji administracyjnej przy braku flagi `Secure` na ciasteczkach.
- **Mitygacja:** Wymuszenie `Secure; HttpOnly; SameSite=Lax` na ciasteczku `clonerd_session`.
- **Następny krok:** Integracja MFA/WebAuthn dla krytycznych operacji w panelu administracyjnym.
