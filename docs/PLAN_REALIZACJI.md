---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "operational_execution_plan_and_backlog",
  "kind": "information",
  "version": 1,
  "title": "Plan Realizacji Zadań i Backlog Ekosystemu Clonerd/Twinerd (Operational Execution Plan)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-26",
  "source_revision": "bd73a67d9d54ebbfe33517677e7878b7ba8eb590",
  "priority": "P1",
  "evidence": [
    "docs/ROADMAP.md",
    "docs/README.md",
    "docs/ARCHITECTURE/ISOLATED_MANAGEMENT_CONTROL_PLANE_AND_KORU_SURVIVAL.md",
    "docs/ARCHITECTURE/PRODUCTION_CLUSTER_DEPLOYMENT_AND_ZERO_TRUST.md"
  ]
}
---

# Plan Realizacji Zadań i Backlog Ekosystemu Clonerd/Twinerd (Operational Execution Plan)

<!-- docs:section summary -->
## Cel i rezultat

Niniejszy dokument stanowi operacyjny plan realizacji zadań (Operational Execution Plan & Backlog) dla całego ekosystemu Clonerd / Twinerd. Zbiera w jednym miejscu pełen inwentarz prac ukończonych oraz precyzyjnie definiuje zadania pozostałe do wykonania w podziale na 5 kluczowych obszarów technologicznych:
1. **Bezpieczny Panel Zarządzający i Asymetryczny Bastion (Port 8888, SSH Push, UriRun Mail, Koru Remediation)**.
2. **Autonomiczny Nadzór Koru i Uzupełnienie Pokrycia Testowego (Self-Improvement Loop)**.
3. **Dynamiczny Kalendarz Dostępności i Rozgłaszanie Incydentów w Czasie Rzeczywistym (`status.clonerd.com`)**.
4. **Wdrożenie i Walidacja Standardu Licencyjnego `wellmanifest/license` (Tomasz Sapletta Prototypowanie.pl)**.
5. **Utwardzanie Binarne i Obfuskacja Kodu (PyO3 `.so`, JavaScript AST Obfuscation, SRI Pinning)**.

Dokument zawiera precyzyjną macierz zadań, przypisanie do repozytoriów, priorytety (P0–P2) oraz mierzalne kryteria akceptacji.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Diagnoza Stanu Bieżącego (Co zostało ukończone i zweryfikowane)

W ramach ostatnich sprintów zrealizowano kluczowe komponenty produkcyjne:
- **Produkcja w Hiszpanii (`31.70.143.182`)**:
  - Wszystkie 10 subdomen (`clonerd.com`, `www`, `app`, `api`, `pay`, `docs`, `status`, `get`, `sh`, `admin`) odpowiadają kodem HTTP 200 OK.
  - Komplet 6 kontenerów produkcyjnych działa w trybie ciągłym: `edge` (Caddy reverse proxy + Let's Encrypt TLS), `app` (FastAPI), `pay` (bramka płatności), `api` (API router), `litellm` (proxy modeli AI), `postgres` (baza danych).
- **Publiczny Kalendarz Dostępności (`status.clonerd.com`)**:
  - Skorygowano przesunięcie kalendarza: 53-tygodniowy widok roczny precyzyjnie mapuje dni tygodnia i miesiące (zgodność z bieżącą datą: wrzesień 2026).
  - Skorygowano liczbę dni operacyjnych: `days_operational: 266` (od 1 stycznia 2026).
  - Wdrożono 3 historyczne znaczniki incydentów (2 okna serwisowe `maintenance` oraz 1 odparty atak `ddos_mitigation`).
- **Natywny Silnik Twinerd w Rust**:
  - Modułowy workspace Rust z czasem startu wirtualizacji < 1 sekundy.
  - Kompilacja release z strippingiem symboli (`strip = true`).
  - Obsługa RFC 8628 Device Flow oraz integracja z prywatnym repozytorium GitHub.
- **Wydzielony Pakiet `clonerd-accounts`**:
  - Samodzielna biblioteka skanowania i wstrzykiwania poświadczeń z adapterami dla Twinerd i Clonerd.
- **Nowy Zestaw Testów Bezpieczeństwa w `app` (34 testy, 100% PASS)**:
  - `tests/test_identity_module.py`: 11 testów modułu tożsamości `server/identity.py`.
  - `tests/test_platform_crypto.py`: 10 testów kryptografii platformowej `server/platform_crypto.py`.
  - `tests/test_service_broker.py`: 9 testów brokera usług `server/service_broker.py`.
  - `tests/test_platform_api.py`: 4 testy API platformy `server/platform_api.py`.
  - Dodano oficjalną konfigurację pomiaru pokrycia `[tool.coverage]` w `pyproject.toml`.

---

### 2. Szczegółowy Backlog Prac Pozostałych Do Wykonania

```mermaid
flowchart TD
    subgraph O1["Obszar 1: Bezpieczny Bastion & Zarządzanie (Port 8888)"]
        T1_1["Wydzielenie instancji zarządczej poza sieć produkcyjną"]
        T1_2["Asymetryczny skrypt aktualizacji SSH z rollbackiem"]
        T1_3["Zintegrowanie powiadomień urirun-mail"]
        T1_4["Autonomiczny strażnik Koru w czasie rzeczywistym"]
    end

    subgraph O2["Obszar 2: Autonomiczny Nadzór Koru i Testy"]
        T2_1["Pokrycie testami pozostałych modułów backendu (schemas, local_identity)"]
        T2_2["Testy DOM i integracyjne komponentów frontendu (web/*.js)"]
        T2_3["Automatyczny generator biletów Koru z raportu coverage.json"]
    end

    subgraph O3["Obszar 3: Dynamiczny Kalendarz status.clonerd.com"]
        T3_1["Relacyjna persystencja incydentów w bazie danych"]
        T3_2["Autoryzowany endpoint POST /api/v1/incidents"]
        T3_3["Strumieniowanie Server-Sent Events (SSE) do przeglądarki"]
    end

    subgraph O4["Obszar 4: Standard Licencyjny wellmanifest/license"]
        T4_1["Audyt nagłówków SPDX (Tomasz Sapletta Prototypowanie.pl)"]
        T4_2["Egzekwowanie podziału: Apache 2.0 (OSS) vs Anti-AI Mining (SaaS)"]
        T4_3["Linter licencyjny pre-commit w rurociągach CI/CD"]
    end

    subgraph O5["Obszar 5: Utwardzanie Binarne i Obfuskacja"]
        T5_1["Kompilacja krytycznych modułów Pythona do PyO3 .so"]
        T5_2["Rurociąg obfuskacji AST JavaScript w procesie release"]
        T5_3["Generowanie i weryfikacja skrótów Subresource Integrity (SRI)"]
    end
```

---

#### Obszar 1: Bezpieczny Panel Zarządzający i Asymetryczny Bastion (Port 8888)

- [ ] **Zadanie 1.1: Architektoniczne wydzielenie panelu zarządzania na dedykowany serwer Bastion**
  - **Repozytorium:** `clonerd-com/cluster`
  - **Priorytet:** P0
  - **Opis:** Panel `cluster_panel` (uruchamiany domyślnie na porcie `8888`) musi działać na niezależnej maszynie (Management Bastion), odizolowanej od sieci publicznej i połączonej z węzłami roboczymi wyłącznie przez VPN (WireGuard/Tailscale) lub asymetryczny klucz SSH. Węzły produkcyjne (w tym Hiszpania `31.70.143.182`) nie mogą mieć dostępu sieciowego ani kluczy SSH do serwera zarządzającego (ochrona przed *lateral movement*).
  - **Kryterium akceptacji:** Brak jakichkolwiek otwartych portów zarządczych na węźle produkcyjnym; firewall blokuje połączenia z węzła produkcyjnego do portu 8888.

- [ ] **Zadanie 1.2: Pełna implementacja i testy skryptu zdalnej aktualizacji przez SSH**
  - **Repozytorium:** `clonerd-com/cluster` (`cluster/scripts/update-node-remote.sh`)
  - **Priorytet:** P0
  - **Opis:** Ukończenie i zautomatyzowanie skryptu `update-node-remote.sh` realizującego asymetryczny push:
    1. Pobranie artefaktów wydania i weryfikacja sumy kontrolnej SHA256.
    2. Bezpieczny transfer przez SSH na wskazany serwer docelowy.
    3. Wykonanie atomowego przeładowania kontenerów Docker Compose.
    4. Weryfikacja healthchecka HTTP 200 OK.
    5. W razie niepowodzenia: automatyczny rollback do poprzedniej wersji kontenera.
  - **Kryterium akceptacji:** Udany test aktualizacji z przełącznikiem `--dry-run` oraz pomyślna weryfikacja procedury automatycznego wycofania zmian w razie awarii kontenera.

- [ ] **Zadanie 1.3: Konfiguracja powiadomień e-mail przez `urirun-mail`**
  - **Repozytorium:** `clonerd-com/cluster` (`cluster/scripts/notify-urirun-email.py`)
  - **Priorytet:** P1
  - **Opis:** Spięcie skryptu `notify-urirun-email.py` z konektorem pocztowym `urirun-mail` z biblioteki `urirun connectors`:
    - Obsługa wysyłki alertów o włamaniach (tripwire alert: nieautoryzowane logowanie, modyfikacja plików systemowych).
    - Obsługa raportów z wdrożeń (sukces/rollback).
    - Buforowanie wiadomości w kolejce dyskowej (`/tmp/clonerd_email_spool/`) w przypadku chwilowego braku łączności sieciowej.
  - **Kryterium akceptacji:** Przetestowana wysyłka alertu testowego z parametrem `--type "security"`, potwierdzenie odbioru w skrzynce administratora.

- [ ] **Zadanie 1.4: Integracja Koru Real-Time Remediation na serwerze zarządzającym**
  - **Repozytorium:** `clonerd-com/cluster`
  - **Priorytet:** P1
  - **Opis:** Uruchomienie demona Koru nasłuchującego na dedykowanym gnieździe UNIX (`/run/user/1000/koru-autopilot-clonerd.sock`). W przypadku wykrycia intruza na którymkolwiek z węzłów roboczych:
    1. Izolacja skompromitowanego kontenera za pomocą reguł `iptables` (przekierowanie ruchu do Tarpitu).
    2. Natychmiastowe utworzenie czystego bliźniaka w oparciu o silnik Twinerd/OverlayFS CoW.
    3. Przełączenie ruchu użytkowników na czysty węzeł bez utraty sesji SSO.
    4. Wysłanie alertu krytycznego przez `urirun-mail`.
  - **Kryterium akceptacji:** Test symulowanego incydentu bezpieczeństwa wykazuje automatyczne odcięcie kontenera w czasie poniżej 5 sekund.

---

#### Obszar 2: Autonomiczny Nadzór Koru i Uzupełnienie Testów (Self-Improvement Loop)

- [ ] **Zadanie 2.1: Uzupełnienie testów jednostkowych dla pominiętych modułów backendu**
  - **Repozytorium:** `clonerd-com/app`
  - **Priorytet:** P1
  - **Opis:** Utworzenie brakujących zestawów testowych dla modułów:
    - `server/integration_models.py`: walidacja modeli integracyjnych i transformacji DTO.
    - `server/local_identity.py`: obsługa magazynu tożsamości lokalnej, mechanizm fallback w trybie offline.
    - `server/schemas.py`: testy serializacji i walidacji schematów Pydantic.
  - **Kryterium akceptacji:** Wzrost całkowitego pokrycia modułów backendowych do minimum 85%; brak nieprzetestowanych plików w `server/`.

- [ ] **Zadanie 2.2: Testy komponentów frontendu w środowisku przeglądarkowym**
  - **Repozytorium:** `clonerd-com/app`
  - **Priorytet:** P1
  - **Opis:** Wdrożenie testów jednostkowych i integracyjnych DOM (za pomocą Vitest/Playwright) dla komponentów JavaScript:
    - `web/data-import.js`: parsowanie plików importu, obsługa błędów formatowania.
    - `web/platform-widgets.js`: renderowanie widżetów platformowych, obsługa zdarzeń kliknięć.
    - `web/service-visuals.js`: animacje i diagramy statusu usług.
    - `web/sync-platform.js`: obsługa synchronizacji danych i odporność na utratę połączenia.
  - **Kryterium akceptacji:** Testy frontendu uruchamiane w rurociągu CI/CD bez błędów; minimum 75% pokrycia logiki w plikach `web/*.js`.

- [ ] **Zadanie 2.3: Automatyczny generator biletów Koru z raportów luki testowej**
  - **Repozytorium:** `clonerd-com/app` (`scripts/koru_test_gap_analyzer.py`)
  - **Priorytet:** P2
  - **Opis:** Opracowanie narzędzia analizującego plik `coverage.json` generowany przez `pytest --cov --cov-report=json`:
    - Wyszukiwanie funkcji i gałęzi warunkowych o pokryciu < 50%.
    - Automatyczne wywoływanie `./project/new-ticket.sh` z precyzyjnie sformatowanym `intent.json` i kryteriami akceptacji.
    - Ograniczenie liczby generowanych biletów do maksymalnie 3 na jeden cykl (ochrona przed zalaniem kolejki).
  - **Kryterium akceptacji:** Narzędzie generuje syntaktycznie poprawny bilet governance przechodzący walidację `GOV-PASS`.

---

#### Obszar 3: Dynamiczny Kalendarz Dostępności i Rozgłaszanie Incydentów w Czasie Rzeczywistym (`status.clonerd.com`)

- [ ] **Zadanie 3.1: Migracja do relacyjnej persystencji incydentów**
  - **Repozytorium:** `clonerd-com/app` (`server/status.py`)
  - **Priorytet:** P1
  - **Opis:** Zastąpienie zahardkodowanej listy `INCIDENTS` w `server/status.py` tabelą w bazie PostgreSQL/SQLite:
    - Pola: `id`, `date`, `component`, `impact_level` (`operational`, `maintenance`, `ddos_mitigation`, `outage`), `duration_minutes`, `description`, `created_at`.
    - Metoda pobierania z pamięcią podręczną (cache in-memory z TTL 30 sekund) w celu minimalizacji obciążenia bazy.
  - **Kryterium akceptacji:** Zmiana wpisu w bazie danych skutkuje natychmiastową aktualizacją odpowiedzi endpointu `/status.json`.

- [ ] **Zadanie 3.2: Endpoint API zarządzania incydentami (`POST /api/v1/incidents`)**
  - **Repozytorium:** `clonerd-com/app` (`server/platform_api.py`)
  - **Priorytet:** P1
  - **Opis:** Wdrożenie zabezpieczonego punktu końcowego API dla administratora:
    - Wymagany nagłówek `Authorization: Bearer <ADMIN_TOKEN>`.
    - Walidacja danych wejściowych zgodnie ze schematem standardu `wellmanifest/status`.
    - Automatyczne odświeżenie rocznego kalendarza dostępności.
  - **Kryterium akceptacji:** Testy integracyjne autoryzacji (odrzucenie 401/403 dla braku tokena, 201 Created dla poprawnego żądania).

- [ ] **Zadanie 3.3: Strumień Server-Sent Events (SSE) dla aktualizacji statusu w czasie rzeczywistym**
  - **Repozytorium:** `clonerd-com/app` (`server/status.py`, `web/status-realtime.js`)
  - **Priorytet:** P2
  - **Opis:** Wdrożenie endpointu `GET /api/v1/status/stream` opartego na protokole SSE:
    - Natychmiastowe rozsyłanie zdarzenia `incident_start`, `incident_update`, `incident_resolved`.
    - Komponent frontendu na `status.clonerd.com` dynamicznie zmienia kolor kafelka w kalendarzu bez przeładowywania strony.
  - **Kryterium akceptacji:** Przeglądarka podłączona do strumienia odbiera zdarzenie w czasie < 500 ms od rejestracji w API.

---

#### Obszar 4: Wdrożenie i Walidacja Standardu Licencyjnego `wellmanifest/license`

- [ ] **Zadanie 4.1: Audyt i standaryzacja nagłówków praw autorskich**
  - **Repozytoria:** Wszystkie repozytoria ekosystemu (`app`, `cluster`, `deployment`, `twinerd`, `docs-clonerd-com`)
  - **Priorytet:** P1
  - **Opis:** Weryfikacja obecności oficjalnego nagłówka praw autorskich we wszystkich plikach źródłowych:
    ```text
    SPDX-License-Identifier: SEE LICENSE IN LICENSE
    Copyright (c) 2026 Tomasz Sapletta Prototypowanie.pl NIP: 5881918662, REGON: 220665410
    All rights reserved.
    ```
  - **Kryterium akceptacji:** 100% plików z nagłówkiem; brak anonimowych lub niespójnych deklaracji praw autorskich.

- [ ] **Zadanie 4.2: Egzekwowanie dwutorowości licencyjnej (Apache 2.0 vs Anti-AI Mining)**
  - **Repozytoria:** Wszystkie repozytoria ekosystemu
  - **Priorytet:** P1
  - **Opis:** Precyzyjne rozdzielenie licencji w zależności od przeznaczenia repozytorium:
    - Repozytoria bibliotek publicznych (np. adaptery SDK, konektory): **Apache 2.0**.
    - Repozytoria SaaS, portale webowe, panele administracyjne i silnik wirtualizacji: **Restrykcyjna licencja komercyjna Anti-AI Mining** z zastrzeżeniem praw do eksploracji tekstów i danych (TDM Opt-Out, Art. 4 Dyrektywy Parlamentu Europejskiego i Rady (UE) 2019/790).
  - **Kryterium akceptacji:** Pliki `LICENSE` we wszystkich repozytoriach odpowiadają profilom ze standardu `wellmanifest/license`.

- [ ] **Zadanie 4.3: Pre-commit Linter zgodności licencyjnej w CI/CD**
  - **Repozytoria:** `docs-clonerd-com`, `app`, `cluster`
  - **Priorytet:** P2
  - **Opis:** Dodanie kroku walidacyjnego w skrypcie `./project/governance-check.sh` sprawdzającego poprawność nagłówka właściciela w nowo dodawanych plikach źródłowych.
  - **Kryterium akceptacji:** Próba dodania pliku bez wymaganego nagłówka kończy się błędem `GOV-LICENSE-001`.

---

#### Obszar 5: Utwardzanie Binarne i Obfuskacja Kodu (Anti-Tamper & Security Hardening)

- [ ] **Zadanie 5.1: Kompilacja krytycznych modułów Pythona do bibliotek natywnych PyO3 `.so`**
  - **Repozytorium:** `clonerd-com/app` / `clonerd-com/twinerd`
  - **Priorytet:** P1
  - **Opis:** Przepisanie kluczowych algorytmów kryptograficznych (`server/platform_crypto.py`), sprawdzania licencji DRM oraz dekodera tokenów grantowych z Pythona do Rust i kompilacja do współdzielonej biblioteki `libclonerd_core.so` przy użyciu PyO3.
  - **Kryterium akceptacji:** Moduł Python importuje natywną bibliotekę `.so`; kod źródłowy logiki weryfikacji DRM nie występuje w postaci tekstowej w kontenerze produkcyjnym.

- [ ] **Zadanie 5.2: Zautomatyzowany rurociąg obfuskacji AST JavaScript**
  - **Repozytorium:** `clonerd-com/app` (`scripts/obfuscate_frontend.py`)
  - **Priorytet:** P1
  - **Opis:** Wdrożenie etapu post-build w procesie budowania obrazów Docker frontendu:
    - Przekształcenie drzewa AST za pomocą `javascript-obfuscator`.
    - Mangle nazw identyfikatorów i funkcji.
    - Szyfrowanie stringów tekstowych z rotacją tablicy kluczy.
    - Wstrzyknięcie blokady debugowania (`debugger;` trap).
  - **Kryterium akceptacji:** Wygenerowany kod w katalogu `web/` jest nieczytelny dla dekompilatorów; funkcjonalność interfejsu pozostaje w 100% zachowana.

- [ ] **Zadanie 5.3: Pinowanie skrótów Subresource Integrity (SRI)**
  - **Repozytoria:** `clonerd-com/docs-clonerd-com`, `clonerd-com/app`
  - **Priorytet:** P2
  - **Opis:** Wdrożenie automatycznego skanera HTML weryfikującego, czy wszystkie znaczniki `<script>` i `<link rel="stylesheet">` posiadają atrybut `integrity="sha384-..."` oraz `crossorigin="anonymous"`.
  - **Kryterium akceptacji:** Brak jakichkolwiek niepodpisanych skryptów zewnętrznych w kodzie HTML stron publicznych.

---

### 3. Macierz Przypisania Zadań do Repozytoriów

| ID | Nazwa Zadania | Repozytorium | Priorytet | Szacowany Czas | Narzędzie Weryfikacji |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **T1.1** | Izolacja Bastionu Zarządzania (port 8888) | `cluster` | P0 | 4h | `nmap`, reguły firewall |
| **T1.2** | Zdalny Updater SSH z SHA256 i Rollbackiem | `cluster` | P0 | 3h | `update-node-remote.sh --dry-run` |
| **T1.3** | Powiadomienia e-mail przez `urirun-mail` | `cluster` | P1 | 2h | `notify-urirun-email.py --type security` |
| **T1.4** | Koru Real-Time Autonomous Remediation | `cluster` | P1 | 5h | Symulacja incydentu / socket test |
| **T2.1** | Testy brakujących modułów backendu | `app` | P1 | 3h | `pytest tests/test_schemas.py` |
| **T2.2** | Testy DOM komponentów frontendu | `app` | P1 | 4h | `npm run test:web` / Playwright |
| **T2.3** | Generator biletów Koru z `coverage.json` | `app` | P2 | 2h | `python3 scripts/koru_gap_analyzer.py` |
| **T3.1** | Relacyjna baza incydentów statusu | `app` | P1 | 3h | `pytest tests/test_status_db.py` |
| **T3.2** | Autoryzowany endpoint `POST /incidents` | `app` | P1 | 2h | `curl -X POST /api/v1/incidents` |
| **T3.3** | Strumień SSE dla kalendarza statusu | `app` | P2 | 3h | Przeglądarkowy test SSE EventSource |
| **T4.1** | Audyt nagłówków SPDX we flocie repozytoriów | Wszystkie | P1 | 2h | Skrypt audytujący nagłówki |
| **T4.2** | Egzekwowanie polityki Apache 2.0 vs Anti-AI | Wszystkie | P1 | 1h | Weryfikacja plików `LICENSE` |
| **T4.3** | Linter licencyjny pre-commit | `governance` | P2 | 2h | `./project/governance-check.sh` |
| **T5.1** | Kompilacja PyO3 `.so` dla kryptografii | `app`/`twinerd`| P1 | 5h | Import `libclonerd_core.so` |
| **T5.2** | Pipeline obfuskacji AST JavaScript | `app` | P1 | 3h | `python3 scripts/obfuscate.py` |
| **T5.3** | Pinowanie skrótów SRI w HTML | `docs`/`app` | P2 | 2h | Weryfikacja nagłówków integralności |

---

<!-- docs:section validation -->
## Weryfikacja

Weryfikacja spójności planu oraz zgodności ze standardem `wellmanifest/docs` (Compact Profile v2):
```bash
# 1. Walidacja zgodności dokumentacji z regułami governance:
PATH="/home/tom/miniconda3/bin:$PATH" ./project/governance-check.sh

# 2. Weryfikacja stanu repozytoriów docelowych:
git status -s
```

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko 1:** Rozproszenie implementacji pomiędzy repozytoriami (`cluster`, `app`, `twinerd`, `docs-clonerd-com`).
  - *Mitygacja:* Ścisłe egzekwowanie kontraktu `wellmanifest/new-project` – każda modyfikacja kodu wyłącznie w dedykowanym worktree alokowanym przez `./project/new-ticket.sh`.
- **Ryzyko 2:** Zablokowanie ruchu legalnych użytkowników podczas automatycznej remediacji Koru.
  - *Mitygacja:* Wykorzystanie dwukanałowej segregacji ruchu (Traffic Shifting) z zachowaniem 70% rezerwy dla sesji uwierzytelnionych przez SSO.
- **Następny krok:**
  1. Złożenie i zatwierdzenie biletu `ticket-024` w repozytorium `docs-clonerd-com`.
  2. Przejście do realizacji zadań krytycznych P0: Zdalny updater SSH (`T1.2`) oraz wydzielenie bastionu zarządczego (`T1.1`).
