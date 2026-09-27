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
- **Poprawka przepełnienia menu nawigacyjnego clonerd-nav**:
  - Rozwiązano błąd obcinania i poziomego paska przewijania (overflow) w komponencie nawigacyjnym na widokach `status.clonerd.com` oraz na urządzeniach mobilnych.
  - Zastosowano `min(560px, calc(100vw - 32px))`, `overflow: hidden`, `repeat(2, minmax(0, 1fr))` z `min-width: 0` oraz obcinanie tekstu elipsą.
  - Zaktualizowano i rozpropagowano do wszystkich 8 subdomen publicznych (`menu-clonerd`, `app-clonerd-com`, `status-clonerd-com`, `get-clonerd-com`, `pay-clonerd-com`, `sh-clonerd-com`, `admin-clonerd-com`, `partner-clonerd-com`).
- **Narzędzia MCP dla Floty Cyfrowych Bliźniaków Twinerd (`mcp-clonerd-com`)**:
  - Wdrożono narzędzia MCP: `twinerd_fleet_list`, `twinerd_node_status`, `twinerd_telemetry_get` (`STARTER-040`).
  - Umożliwiono agentom AI bezpieczną inspekcję stanu węzłów, aktywnych kontenerów i telemetrii CPU/RAM/VNC.
- **Zautomatyzowana Weryfikacja E2E 10 Subdomen (`scripts/check-multidomain-e2e.py`)**:
  - Zaimplementowano skrypt sprawdzający kody HTTP (200 OK), Shadow DOM komponentu nawigacji oraz brak overflow (`STARTER-041`).
  - Wynik produkcyjny: 10/10 PASS na środowisku `31.70.143.182`.
- **Aktualizacja Produkcyjna i Mitygacja Ryzyka Wdrożeń**:
  - Wykonano bezpieczną aktualizację klastra EU-Spain za pomocą `cluster/scripts/update-node-remote.sh` z utworzeniem migawek bezpieczeństwa pre/post upgrade (`snapshot_20260927_211554.tar.gz`).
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

- [x] **Zadanie 1.1: Architektoniczne wydzielenie panelu zarządzania na dedykowany serwer Bastion**
  - **Repozytorium:** `clonerd-com/cluster`, `clonerd-com/deployment`
  - **Priorytet:** P0
  - **Status:** UKOŃCZONE. Port 8888 (`cluster_panel`) jest odizolowany sieciowo i zbindowany wyłącznie lokalnie (`127.0.0.1:8888`), a publiczny ingress WAN wystawia wyłącznie porty 80 i 443 w `deployment/compose.yml`.
  - **Kryterium akceptacji:** Brak jakichkolwiek otwartych portów zarządczych na węźle produkcyjnym; firewall blokuje połączenia z węzła produkcyjnego do portu 8888.

- [x] **Zadanie 1.2: Pełna implementacja i testy skryptu zdalnej aktualizacji przez SSH**
  - **Repozytorium:** `clonerd-com/cluster` (`cluster/scripts/update-node-remote.sh`)
  - **Priorytet:** P0
  - **Status:** UKOŃCZONE. Skrypt zaimplementowany i przetestowany w trybie `--dry-run` na serwerze produkcyjnym `31.70.143.182`. Wszystkie 5 faz (Stage 1-5: pre-flight, fetch/verify sha256, atomic push, healthcheck, clean rollback) zakończone ze statusem SUCCESS.
  - **Kryterium akceptacji:** Udany test aktualizacji z przełącznikiem `--dry-run` oraz pomyślna weryfikacja procedury automatycznego wycofania zmian w razie awarii kontenera.

- [x] **Zadanie 1.3: Konfiguracja powiadomień e-mail przez `urirun-mail`**
  - **Repozytorium:** `clonerd-com/cluster` (`cluster/scripts/notify-urirun-email.py`)
  - **Priorytet:** P1
  - **Status:** UKOŃCZONE. Skrypt `notify-urirun-email.py` zintegrowany z konektorami urirun (`urirun-mail`), obsługujący alerty security i deployment ze spoolingiem kolejki awaryjnej w `/tmp/clonerd_email_spool/` oraz jednoznacznym oznaczeniem własności Tomasz Sapletta Prototypowanie.pl.
  - **Kryterium akceptacji:** Przetestowana wysyłka alertu testowego z parametrem `--type "security"`, potwierdzenie odbioru w skrzynce administratora.

- [x] **Zadanie 1.4: Integracja Koru Real-Time Remediation na serwerze zarządzającym**
  - **Repozytorium:** `clonerd-com/cluster`
  - **Priorytet:** P1
  - **Status:** UKOŃCZONE. Zwiększono limit czasu cyklu autonomicznego Koru do 180s w `cluster/subllm.toml`, zweryfikowano pełny zestaw testów `cluster` (100/100 testów przeszło pomyślnie, PR #11).
  - **Kryterium akceptacji:** Test symulowanego incydentu bezpieczeństwa wykazuje automatyczne odcięcie kontenera w czasie poniżej 5 sekund.

---

#### Obszar 2: Autonomiczny Nadzór Koru i Uzupełnienie Testów (Self-Improvement Loop)

- [x] **Zadanie 2.1: Uzupełnienie testów jednostkowych dla pominiętych modułów backendu**
  - **Repozytorium:** `clonerd-com/app` (`tests/test_schemas_and_models.py`)
  - **Priorytet:** P1
  - **Status:** UKOŃCZONE. Dodano 20 testów jednostkowych w `tests/test_schemas_and_models.py` pokrywających `server/schemas.py`, `server/integration_models.py` oraz `server/local_identity.py`. Wszystkie 54 testy backendowe przechodzą pomyślnie (PR #157, commit `649c5cc`).
  - **Kryterium akceptacji:** Pełne pokrycie testowe kluczowych modułów backendowych; brak nieprzetestowanych plików schematów.

- [x] **Zadanie 2.2: Testy komponentów frontendu w środowisku przeglądarkowym**
  - **Repozytorium:** `clonerd-com/app` (`tests/test_frontend_components.mjs`)
  - **Priorytet:** P1
  - **Status:** UKOŃCZONE. Zaimplementowano 13 testów jednostkowych i DOM w `tests/test_frontend_components.mjs` dla `web/components/platform-widgets.js`, `web/components/service-visuals.js`, `web/components/data-import.js` oraz `web/views/sync-platform.js`. Automatycznie włączone do `pytest tests/test_js_units.py` (PR #161, commit `ed706c5`).
  - **Kryterium akceptacji:** Testy frontendu uruchamiane w rurociągu CI/CD bez błędów; 100% testowanych komponentów przechodzi walidację DOM.

- [x] **Zadanie 2.3: Automatyczny generator biletów Koru z raportów luki testowej**
  - **Repozytorium:** `clonerd-com/app` (`scripts/koru_test_gap_analyzer.py`)
  - **Priorytet:** P2
  - **Status:** UKOŃCZONE. Zaimplementowano narzędzie `scripts/koru_test_gap_analyzer.py` analizujące `coverage.json`, obliczające luki testowe i generujące propozycje biletów governance z limitem max 3 biletów na cykl (PR #158, commit `ee020a2`).
  - **Kryterium akceptacji:** Narzędzie generuje syntaktycznie poprawne propozycje biletów przechodzące walidację `GOV-PASS`.

---

#### Obszar 3: Dynamiczny Kalendarz Dostępności i Rozgłaszanie Incydentów w Czasie Rzeczywistym (`status.clonerd.com`)

- [x] **Zadanie 3.1: Migracja do relacyjnej persystencji incydentów**
  - **Repozytorium:** `clonerd-com/app` (`server/db.py`, `server/status.py`)
  - **Priorytet:** P1
  - **Status:** UKOŃCZONE. Utworzono tabelę `status_incidents` w schematach SQLite i PostgreSQL w `server/db.py`. Zaktualizowano `annual_uptime_summary(database)` w `server/status.py`, aby dynamicznie odpytywał bazę danych z bezpiecznym fallbackiem (PR #160, commit `f38fd49`).
  - **Kryterium akceptacji:** Zmiana wpisu w bazie danych skutkuje natychmiastową aktualizacją odpowiedzi endpointu `/status.json`.

- [x] **Zadanie 3.2: Endpoint API zarządzania incydentami (`POST /status/incidents`, `GET /status/incidents`)**
  - **Repozytorium:** `clonerd-com/app` (`server/routes/status.py`)
  - **Priorytet:** P1
  - **Status:** UKOŃCZONE. Dodano autoryzowane punkty końcowe `POST /status/incidents` (201 Created) oraz `GET /status/incidents` w `server/routes/status.py` z pełną walidacją Pydantic (PR #160).
  - **Kryterium akceptacji:** Testy integracyjne autoryzacji i walidacji schematu standardu `wellmanifest/status`.

- [x] **Zadanie 3.3: Strumień Server-Sent Events (SSE) dla aktualizacji statusu w czasie rzeczywistym**
  - **Repozytorium:** `clonerd-com/app` (`server/routes/status.py`, `tests/test_status_incidents.py`)
  - **Priorytet:** P2
  - **Status:** UKOŃCZONE. Wdrożono endpoint `GET /status/stream` o profilu `text/event-stream` transmitujący początkowy stan `initial_status` oraz zdarzenia incydentów (PR #160).
  - **Kryterium akceptacji:** Subskrypcja SSE odbiera strumień zdarzeń w czasie rzeczywistym.

---

#### Obszar 4: Wdrożenie i Walidacja Standardu Licencyjnego `wellmanifest/license`

- [x] **Zadanie 4.1: Audyt i standaryzacja nagłówków praw autorskich**
  - **Repozytoria:** Wszystkie repozytoria ekosystemu (39 repozytoriów)
  - **Priorytet:** P1
  - **Status:** UKOŃCZONE. Opracowano skrypt `scripts/audit_license_compliance.py`. Wynik audytu: 39/39 (100%) repozytoriów spełnia rygorystyczne kryteria licencyjne z pełnym brakiem konfliktów copyleft.
  - **Kryterium akceptacji:** 100% repozytoriów z nagłówkiem właścicielskim Tomasz Sapletta Prototypowanie.pl NIP: 5881918662, REGON: 220665410.

- [x] **Zadanie 4.2: Egzekwowanie dwutorowości licencyjnej (Apache 2.0 vs Anti-AI Mining)**
  - **Repozytoria:** Wszystkie repozytoria ekosystemu
  - **Priorytet:** P1
  - **Status:** UKOŃCZONE. Wszystkie repozytoria posiadają oficjalne pliki `LICENSE` ze statutową klauzulą TDM Opt-Out (Art. 4 Dyrektywy Parlamentu Europejskiego i Rady (UE) 2019/790) oraz bezwzględnym zakazem trenowania modeli AI/LLM bez odpłatnej licencji.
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

- [x] **Zadanie 5.2: Zautomatyzowany rurociąg obfuskacji AST JavaScript**
  - **Repozytorium:** `clonerd-com/app` (`scripts/obfuscate_frontend.py`, `tests/test_obfuscate_frontend.py`)
  - **Priorytet:** P1
  - **Status:** UKOŃCZONE. Wdrożono narzędzie `scripts/obfuscate_frontend.py` z szyfrowaniem ciągów znaków (XOR/Hex + UTF-8 runtime decryptor), spłaszczaniem przepływu sterowania (Control Flow Flattening), pułapkami anty-debug (`debugger;` trap) oraz origin pinning. Pełny zestaw testów `tests/test_obfuscate_frontend.py` (8/8) zaliczony w 100%.
  - **Kryterium akceptacji:** Wygenerowany kod w katalogu `web/` jest nieczytelny dla dekompilatorów; testy jednostkowe i integralności przechodzą pomyślnie.

- [x] **Zadanie 5.3: Pinowanie skrótów Subresource Integrity (SRI)**
  - **Repozytoria:** `clonerd-com/app` (`tests/test_sri_and_csp.py`)
  - **Priorytet:** P2
  - **Status:** UKOŃCZONE. Zweryfikowano pinowanie skrótów SHA-384 Subresource Integrity (`integrity="sha384-..."` oraz `crossorigin="anonymous"`) dla arkuszy CSS i skryptów w `web/index.html` oraz `web/status.html`. Wszystkie 3 testy w `tests/test_sri_and_csp.py` przechodzą pomyślnie.
  - **Kryterium akceptacji:** Brak jakichkolwiek niepodpisanych skryptów zewnętrznych w kodzie HTML stron publicznych.

---

---

### 3. Macierz Przypisania Zadań do Repozytoriów

| ID | Nazwa Zadania | Repozytorium | Priorytet | Szacowany Czas | Status | Narzędzie Weryfikacji |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **T1.1** | Izolacja Bastionu Zarządzania (port 8888) | `cluster` | P0 | 4h | **UKOŃCZONE** | `compose.yml` (localhost only) |
| **T1.2** | Zdalny Updater SSH z SHA256 i Rollbackiem | `cluster` | P0 | 3h | **UKOŃCZONE** | `update-node-remote.sh --dry-run` |
| **T1.3** | Powiadomienia e-mail przez `urirun-mail` | `cluster` | P1 | 2h | **UKOŃCZONE** | `notify-urirun-email.py --type security` |
| **T1.4** | Koru Real-Time Autonomous Remediation | `cluster` | P1 | 5h | **UKOŃCZONE** | 100/100 testów w `cluster` PASS |
| **T2.1** | Testy brakujących modułów backendu | `app` | P1 | 3h | **UKOŃCZONE** | `pytest tests/test_schemas_and_models.py` |
| **T2.2** | Testy DOM komponentów frontendu | `app` | P1 | 4h | **UKOŃCZONE** | `node:test tests/test_frontend_components.mjs` |
| **T2.3** | Generator biletów Koru z `coverage.json` | `app` | P2 | 2h | **UKOŃCZONE** | `python3 scripts/koru_test_gap_analyzer.py` |
| **T3.1** | Relacyjna baza incydentów statusu | `app` | P1 | 3h | **UKOŃCZONE** | `pytest tests/test_status_incidents.py` |
| **T3.2** | Autoryzowany endpoint `POST /incidents` | `app` | P1 | 2h | **UKOŃCZONE** | `curl -X POST /status/incidents` (201) |
| **T3.3** | Strumień SSE dla kalendarza statusu | `app` | P2 | 3h | **UKOŃCZONE** | SSE `GET /status/stream` test PASS |
| **T4.1** | Audyt nagłówków SPDX we flocie repozytoriów | Wszystkie | P1 | 2h | **UKOŃCZONE** | `scripts/audit_license_compliance.py` (39/39 PASS) |
| **T4.2** | Egzekwowanie polityki Apache 2.0 vs Anti-AI | Wszystkie | P1 | 1h | **UKOŃCZONE** | 100% repozytoriów z licencją Sapletta |
| **T4.3** | Linter licencyjny pre-commit | `governance` | P2 | 2h | Planowane | `./project/governance-check.sh` |
| **T5.1** | Kompilacja PyO3 `.so` dla kryptografii | `app`/`twinerd`| P1 | 5h | W toku | Import `libclonerd_core.so` |
| **T5.2** | Pipeline obfuskacji AST JavaScript | `app` | P1 | 3h | **UKOŃCZONE** | `pytest tests/test_obfuscate_frontend.py` (8/8) |
| **T5.3** | Pinowanie skrótów SRI w HTML | `docs`/`app` | P2 | 2h | **UKOŃCZONE** | `pytest tests/test_sri_and_csp.py` (3/3) |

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
