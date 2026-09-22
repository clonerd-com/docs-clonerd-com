# Zunifikowana Mapa Menu, Kontekstów i Akcji Clonerd

Dokumentacja referencyjna generowana automatycznie z kodu źródłowego i schematów katalogu platformy Clonerd.
Zapewnia pełną zgodność metadanych procesów (`proc://`), akcji CQRS i widoków aplikacji.

---

## 1. Topologia Kontekstów (Surfaces)

```mermaid
flowchart TD
    App["Clonerd Control App"]
    App --> W["WORK<br/><small>Operacje i Digital Twins</small>"]
    App --> M["MANAGER<br/><small>Zespoły, Projekty i Zadania</small>"]
    App --> B["ROZLICZENIA / BILLING<br/><small>Finanse, Faktury i KSeF</small>"]
    App --> C["ADMIN / CONFIG<br/><small>Synchronizacja i Ustawienia</small>"]

    W --> W1["overview (Przegląd)"]
    W --> W2["services (Usługi i Aplikacje)"]
    W --> W3["accounts (Moje nerdy)"]
    W --> W4["hosts (Hosty i Maszyny)"]
    W --> W5["devices (Urządzenia)"]

    M --> M1["manager (Projekty i Tickety)"]
    M --> M2["teams (Zespoły)"]
    M --> M3["connectors (Połączenia API)"]
    M --> M4["plans (Plany wykonania)"]
    M --> M5["audit (Audyt operacji)"]

    B --> B1["billing (Płatności)"]
    B --> B2["orders (Zamówienia)"]
    B --> B3["invoices (Faktury)"]
    B --> B4["payments (Karty)"]
    B --> B5["billing_address (Adres firmy)"]

    C --> C1["connectors (Konektory)"]
    C --> C2["sync (Synchronizacja)"]
    C --> C3["settings (Ustawienia)"]
    C --> C4["diagnostics (Ślad DSL)"]
    C --> C5["registry (Rejestr widoków)"]
    C --> C6["downloads (Pobieranie)"]
```

---

## 2. Wykaz Widoków według Kontekstów Roboczych

### Kontekst: WORK
Kontekst codziennej pracy operacyjnej — zarządzanie tożsamościami cyfrowych bliźniaków (Digital Twins), fizycznymi i wirtualnymi maszynami, skanowanie urządzeń i dostęp do aplikacji.

- **[Przegląd](./views/overview.md)** (`view=overview`): Centralny pulpit operacyjny użytkownika. Prezentuje podsumowanie tożsamości cyfrowych (Digital Twins), status węzłów roboczych, aktywne sesje noVNC oraz skróty do inspekcji środowiska.
- **[Moje nerdy (Digital Twins)](./views/accounts.md)** (`view=accounts`): Rejestr i konfigurator cyfrowych bliźniaków (Digital Twins). Pozwala na łączenie tożsamości przeglądarek, subskrypcji AI i narzędzi programistycznych w spójne profile przypisane do projektów i maszyn.
- **[Hosty i Maszyny](./views/hosts.md)** (`view=hosts`): Zarządzanie infrastrukturą wykonawczą: lokalne stacje robocze, zdalne serwery VPS oraz dedykowane maszyny z GPU (np. pc-nvidia) ze zintegrowanym podglądem sesji noVNC.
- **[Usługi i Aplikacje](./views/services.md)** (`view=services`): Wykaz usług gotowych do sklonowania: serwery MCP (FileSystem, Git, Terminal), proxy LLM (Ollama, SubLLM), konta dostawców AI oraz aplikacje deweloperskie (Cursor, VS Code, przeglądarki).
- **[Urządzenia](./views/devices.md)** (`view=devices`): Wykaz sparowanych komputerów i urządzeń użytkownika. Pozwala na bezpieczne łączenie fizycznych maszyn za pomocą jednorazowych kodów parowania (Pairing Codes).

### Kontekst: MANAGER
Kontekst managerski — nadzór nad projektami, tablica zadań Kanban (zintegrowana z GitHub / Jira / .planfile), konektory API i modele LLM per zespół, zatwierdzanie audytowalnych planów zmian oraz rejestr audytu.

- **[Manager: Projekty i Tickety](./views/manager.md)** (`view=manager`): Widok koordynacji prac i autonomicznego agenta. Zawiera tablicę zadań Kanban (Backlog, W toku, Review, Gotowe), konsolę poleceń agenta oraz zestawienie projektów i podłączonych konektorów.
- **[Zespoły](./views/teams.md)** (`view=teams`): Zarządzanie strukturą organizacyjną, budżetami miesięcznymi USD na zapytania LLM oraz członkami zespołu z rolami (Admin / Member).
- **[Połączenia API](./views/connectors.md)** (`view=connectors`): Rejestr i konfigurator połączeń z zewnętrznymi API AI (OpenAI, Anthropic, Gemini, Ollama, Cloudflare, Hetzner). Zapewnia szyfrowane przechowywanie kluczy i bezpieczną rotację.
- **[Plany wykonania (Planfile)](./views/plans.md)** (`view=plans`): Fundament bezpieczeństwa Clonerd (Plan-Approval Model). Każda zmiana stanu środowiska generuje plan audytowalny, który wymaga jawnego zatwierdzenia przed wykonaniem.
- **[Audyt operacji](./views/audit.md)** (`view=audit`): Niezmienny rejestr zdarzeń (Audit Log) zgodny ze standardem wellmanifest/logs. Rejestruje dokładny czas, tożsamość, rodzaj operacji i identyfikator zasobu.

### Kontekst: ROZLICZENIA / BILLING
Kontekst finansowo-księgowy — zamówienia, faktury VAT zintegrowane z KSeF i wFirma, konfiguracja kart płatniczych oraz dane rozliczeniowe firmy.

- **[Płatności i Rozliczenia](./views/billing.md)** (`view=billing`): Podsumowanie planu subskrypcyjnego, miesięcznego zużycia transferu i tokenów, estymacji kosztów oraz statusu metod płatności.
- **[Zamówienia](./views/orders.md)** (`view=orders`): Historia i status zamówień doładowań konta, licencji oraz pakietów godzin maszynowych GPU.
- **[Faktury](./views/invoices.md)** (`view=invoices`): Rejestr faktur VAT wystawianych automatycznie za pośrednictwem wFirma i zgłaszanych do Krajowego Systemu e-Faktur (KSeF).
- **[Konfiguracja Płatności](./views/payments.md)** (`view=payments`): Bezpieczne zarządzanie instrumentami płatniczymi (karty z autoryzacją 3D Secure, polecenia zapłaty, metody zapasowe).
- **[Adres rozliczeniowy](./views/billing_address.md)** (`view=billing_address`): Dane firmy, NIP, adres rejestrowy i e-mail księgowy wykorzystywane do generowania faktur w KSeF.

### Kontekst: ADMIN / CONFIG
Kontekst konfiguracji technicznej i platformowej — synchronizacja stanu P2P, preferencje motywu i układu, ślad zdarzeń DSL i odtwarzanie sesji, rejestr schematów oraz centrum pobierania instalatorów.

- **[Połączenia API](./views/connectors.md)** (`view=connectors`): Rejestr i konfigurator połączeń z zewnętrznymi API AI (OpenAI, Anthropic, Gemini, Ollama, Cloudflare, Hetzner). Zapewnia szyfrowane przechowywanie kluczy i bezpieczną rotację.
- **[Synchronizacja](./views/sync.md)** (`view=sync`): Status dwukierunkowej replikacji danych pomiędzy pamięcią przeglądarki, lokalnym demonem a rejestrem chmurowym z obsługą pracy offline.
- **[Ustawienia](./views/settings.md)** (`view=settings`): Dostosowanie motywu (Dark, Light, Warm), układu (Desktop, Mobile, Chat), zarządzanie poświadczeniami logowania, zmiana hasła oraz status integracji runtime LLM Account Hub.
- **[Ślad i odtwarzanie](./views/diagnostics.md)** (`view=diagnostics`): Narzędzie inspekcji DSL, podglądu śladu wykonania (Trace Events) oraz deterministycznego odtwarzania sesji (Replay) klatka po klatce.
- **[Rejestr widoków](./views/registry.md)** (`view=registry`): Katalog schematów interfejsu użytkownika, encji katalogowych oraz odwzorowań procesów URI `proc://` na procedury systemowe.
- **[Pobierz aplikację](./views/downloads.md)** (`view=downloads`): Dostęp do oficjalnych paczek binarnych Clonerd CLI i Desktop dla systemów Linux (deb/rpm/sh), macOS (dmg/brew) oraz Windows (msi/winget).


---

## 3. Zasada Plan-Approval Model (Bezpieczeństwo zmian)

```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant Form as Edytor formularza
    participant Plan as Generator planu (makePlan)
    participant Review as Widok plans (tab=plan)
    participant Exec as Egzekutor (executePlan)

    U->>Form: Wprowadzenie zmian konfiguracji
    Form->>Plan: Przygotuj plan (record.save)
    Note over Plan: Zmiana NIE jest wdrażana od razu
    Plan-->>Review: Utworzenie Planu (awaiting_approval)
    Review-->>U: Prezentacja dokładnego diffa zmian
    U->>Exec: Kliknięcie: Zatwierdź i wykonaj plan
    Exec->>Exec: Wdrożenie w środowisku i wpis do audytu
    Exec-->>U: Potwierdzenie sukcesu (succeeded)
```

---

*Dokument wygenerowany automatycznie przez `docs/generate_view_docs.py` — weryfikowany w ramach `wellman check`.*
