# Architektura Kontroli Dostępu i Uprawnień Administracyjnych (DSL)

Dokument opisuje architekturę kontroli dostępu, podziału uprawnień oraz przepływu sesji pomiędzy subdomenami ekosystemu Clonerd (`user.clonerd.com`, `app.clonerd.com`, `admin.clonerd.com`, `pay.clonerd.com`) w oparciu o deklaratywną specyfikację DSL (`semcod.access-control.dsl/v1`).

---

## 1. Koncepcja Wielodomenowa i Izolacja Danych

Ekosystem Clonerd opiera się na separacji domenowej odpowiedzialności:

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

### Podział odpowiedzialności domen:
1. **`user.clonerd.com`**: Centrala tożsamości użytkownika. Zarządzanie profilem, lista aktywnych urządzeń, historia rozliczeń, zmiana haseł i kluczy. Dostępna dla każdego zarejestrowanego użytkownika (konta bezpłatne i płatne).
2. **`app.clonerd.com`**: Środowisko pracy bieżącej (PWA). Uruchamianie cyfrowych bliźniaków (Digital Twins), czat z autonomicznymi nerdami, edytory i podgląd noVNC. Dostępna dla użytkowników darmowych i zespołowych w ramach przydzielonych zasobów.
3. **`admin.clonerd.com`**: Dedykowany panel administracji platformowej i zespołowej. Umożliwia zarządzanie członkami zespołu, alokację budżetów na modele LLM, delegowanie ról oraz definiowanie polityk bezpieczeństwa integracji zewnętrznych (np. GitHub, Jira, OneDev).
4. **`pay.clonerd.com`**: Bramka transakcyjna obsługująca płatności za subskrypcje komercyjne (m.in. Plan Teams).

---

## 2. Model Maszyny Stanów Uprawnień (DSL State Machine)

Poniższy diagram ilustruje cykl życia uprawnień użytkownika i warunki odblokowania dostępu do panelu administracyjnego:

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

---

## 3. Sekwencja Uwierzytelniania, Płatności i Przelogowania (SSO)

Dzięki współdzielonemu ciasteczku domenowemu (`domain=.clonerd.com`), użytkownik po opłaceniu planu zachowuje bezszwową tożsamość we wszystkich serwisach:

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

---

## 4. Zasada Założyciela: Dlaczego pierwszy w zespole jest Adminem?

W architekturze Clonerd obowiązuje zasada **„Founder is First Admin”**:
* Użytkownik, który zakłada i opłaca zespół wieloosobowy, ponosi odpowiedzialność finansową za budżet tokenów i zasoby obliczeniowe.
* System automatycznie przypisuje mu rolę `owner` w bazie danych w tabeli `memberships`.
* Właściciel zespołu posiada wyłączne prawo do:
  1. Zapraszania i usuwania członków zespołu.
  2. Przydzielania ról zarządczych (`admin`) i wykonawczych (`member`).
  3. Konfiguracji limitów budżetowych USD na zapytania modeli LLM.
  4. Definiowania polityk integracji API (np. uprawnienia do repozytoriów kodu i systemów ticketowych).

---

## 5. Granice Bezpieczeństwa Integracji Zewnętrznych (GitHub / Jira Guardrails)

Kluczowym elementem panelu `admin.clonerd.com` jest kontrola dostępu do danych z zewnętrznych API (np. GitHub, Jira, OneDev):
* **Bezpieczny zakres (Dozwolony dla Agenta)**:
  * Odczyt i synchronizacja zadań/ticketów z tablic Kanban.
  * Zapis komentarzy i statusów realizacji w ramach otwartych zadań.
* **Granica blokady (Wymuszana przez bramkę administracyjną)**:
  * Agenci AI w `app.clonerd.com` **nie mogą** wywoływać operacji generowania nowych tokenów dostępowych (np. GitHub Personal Access Tokens).
  * Wyklucza to ryzyko eskalacji uprawnień w przypadku prompt injection lub przejęcia kontekstu agenta.
  * Zmiana i rotacja kluczy integracyjnych wymaga uwierzytelnionej sesji Właściciela w `admin.clonerd.com`.

---

## 6. Specyfikacja DSL: `semcod.access-control.dsl/v1`

Poniżej przedstawiono fragment deklaratywnego pliku [`docs/dsl/entitlements-access.dsl.json`](file:///home/tom/github/clonerd-com/docs-clonerd-com/docs/dsl/entitlements-access.dsl.json) standaryzującego te reguły:

```json
{
  "schema": "semcod.access-control.dsl/v1",
  "generator": "semcod-dsl/v1",
  "title": "Clonerd Multi-Domain Access Control & Entitlement DSL",
  "entitlement_policy": {
    "evaluator": "Teams.check_admin_entitlements",
    "rule_expression": "is_platform_admin OR has_active_teams_subscription OR (managed_teams.length > 0 AND role IN ['owner', 'admin'])",
    "gating_matrix": [
      {
        "state": "solo_free",
        "has_teams_plan": false,
        "can_access_admin": false,
        "paywall_url": "https://pay.clonerd.com/checkout?plan=teams",
        "http_denial_status": 402
      },
      {
        "state": "team_founder_paid",
        "has_teams_plan": true,
        "role_in_team": "owner",
        "can_access_admin": true,
        "paywall_url": null,
        "admin_console_access": "GRANTED"
      }
    ]
  }
}
```
