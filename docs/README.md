---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "central_docs_catalog_index",
  "kind": "information",
  "version": 1,
  "title": "Centralny Katalog Dokumentacji Ekosystemu Clonerd (wellmanifest/docs v2)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-26",
  "source_revision": "bd73a67d9d54ebbfe33517677e7878b7ba8eb590",
  "priority": "P1",
  "evidence": [
    "docs/FEATURE/ACCOUNTS_AND_TWIN_ORCHESTRATION.md",
    "docs/ARCHITECTURE/PRODUCTION_CLUSTER_DEPLOYMENT_AND_ZERO_TRUST.md",
    "docs/PLAN_REALIZACJI.md"
  ]
}
---

# Centralny Katalog Dokumentacji Ekosystemu Clonerd

<!-- docs:section summary -->
## Cel i rezultat

Repozytorium `clonerd-com/docs-clonerd-com` stanowi centralny portal wiedzy, specyfikacji architektonicznych, instrukcji wdrożeniowych oraz katalogu funkcji dla całego ekosystemu Clonerd. Wszystkie dokumenty w niniejszym katalogu są zgodne ze standardem `wellmanifest/docs` (Compact Profile v2, DOCS-009).

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Specyfikacje Funkcjonalne (`docs/FEATURE/`)

- [Panel Zarządzania Flotą Klastrów i Selektywna Migracja Tenantów](FEATURE/CLUSTER_FLEET_MANAGER.md) (`CLUSTER_FLEET_MANAGER.md`):
  Orkiestracja wieloregionalnych klastrów, selektywna bezprzestojowa migracja tenantów, bezpośrednia edycja IP w Cloudflare DNS, separacja domenowa (`*.local` vs `*.clonerd.com`), cykliczny harmonogram z 1-kliknięciowym rollbackiem oraz audyt CIS Linux Benchmark.
- [Autonomiczny Nadzór i Triage Ticketów (Koru, Planfile i SubLLM)](FEATURE/AUTONOMOUS_TICKET_MANAGEMENT.md) (`AUTONOMOUS_TICKET_MANAGEMENT.md`):
  Dwukierunkowa synchronizacja Planfile co 60 sekund, SubLLM Security Triage z ochroną przed prompt injection i atakami na powłokę, atomowa dekompozycja zadań, automatyczna komunikacja z użytkownikiem oraz pętla wykonawcza Koru runner (`koru --queue --loop`).
- [Publiczny Kalendarz Dostępności (status.clonerd.com) i Wskaźniki DDoS](FEATURE/ANNUAL_UPTIME_CALENDAR.md) (`ANNUAL_UPTIME_CALENDAR.md`):
  53-tygodniowy kalendarz roczny (365 dni) w stylu GitHub, wskaźniki incydentów (zielony 100%, pomarańczowy okna serwisowe, czerwony ataki DDoS), interaktywne dymki informacyjne oraz maszynowy punkt integracji JSON (`GET /status.json`).
- [Bramka Uprawnień Administracyjnych i Paywall (Plan Teams)](FEATURE/ADMIN_ENTITLEMENTS_AND_PAYWALL.md) (`ADMIN_ENTITLEMENTS_AND_PAYWALL.md`):
  Zasada „Founder is First Admin”, ochrona panelu `admin.clonerd.com`, kontrola subskrypcji Teams, specyfikacja reguł DSL oraz izolacja transakcji demo.
- [Kod Zaproszenia od Administratora (CLONERD_INVITE_CODE)](FEATURE/ADMIN_INVITE_CODE.md) (`ADMIN_INVITE_CODE.md`):
  Zabezpieczenie przed otwartą rejestracją, kontrola budżetów tokenów LLM, rotacja kodów oraz obsługa błędu `ERR_INVITE_CODE_INVALID`.
- [Tryb Demonstracyjny i Automatyczny Reset Bazy Sandbox (demo.sqlite3)](FEATURE/DEMO_MODE_DATABASE.md) (`DEMO_MODE_DATABASE.md`):
  Bezpieczne środowisko sandbox bez ryzyka kontaminacji danych produkcyjnych, automatyczny reset bazy przy każdym wejściu z czystego szablonu `demo-template.sqlite3`.
- [Aktywacja i Parowanie Urządzeń (Device Activation & Pairing)](FEATURE/DEVICE_ACTIVATION.md) (`DEVICE_ACTIVATION.md`):
  Bezpieczne parowanie lokalnych maszyn i demonów z centralną tożsamością Clonerd za pomocą 8-znakowych kodów grantu, skanowanie lokalnych serwerów MCP i modeli LLM.
- [Natywny Silnik Cyfrowych Bliźniaków Twinerd w Języku Rust](FEATURE/TWINERD_RUST_CORE.md) (`TWINERD_RUST_CORE.md`):
  Modułowy silnik wirtualizacji stacji roboczych o czasie startu < 1 sekundy (50x szybciej niż Python), architektura zero-copy OverlayFS CoW, natywny asynchroniczny mostek RFB/VNC do WebSocket w Tokio, RFC 8628 Device Flow oraz unifikacja interfejsu web.
- [Orkiestracja Silników Twinerd i Clonerd z Pakietem clonerd-accounts](FEATURE/ACCOUNTS_AND_TWIN_ORCHESTRATION.md) (`ACCOUNTS_AND_TWIN_ORCHESTRATION.md`):
  Porównanie możliwości replikacyjnych silnika Rust Twinerd vs Python Clonerd, architektura wydzielonego modułu poświadczeń `clonerd-accounts` oraz podręcznik integracji CLI i wstrzykiwania zmiennych do bliźniaków.

### 2. Architektura i Projekcje Sieciowe (`docs/ARCHITECTURE/`)

- [Wielowarstwowa Architektura Zabezpieczeń i Ochrona przed Kopiowaniem (Anti-Tamper & On-Premise DRM)](ARCHITECTURE/SECURITY_AND_ANTI_TAMPER.md) (`SECURITY_AND_ANTI_TAMPER.md`):
  4-warstwowa strategia obrony: obfuskacja AST i szyfrowanie stringów frontendowych, monolityczna kompilacja Rust z wyczyszczonymi symbolami (stripped ELF), blokada debugowania w czasie wykonywania (`PTRACE_TRACEME`, `TracerPid != 0`, `obfstr`) oraz sprzętowy węzeł DRM z podpisem Ed25519 dla instalacji on-premise.
- [Architektura Produkcyjna Klastra EU-Spain i Asymetryczny Bastion Zero-Trust](ARCHITECTURE/PRODUCTION_CLUSTER_DEPLOYMENT_AND_ZERO_TRUST.md) (`PRODUCTION_CLUSTER_DEPLOYMENT_AND_ZERO_TRUST.md`):
  Oficjalna topologia wdrożenia w Hiszpanii (`31.70.143.182`), 10 publicznych domen (100% 200 OK), odwrotne proxy Caddy z Let's Encrypt i ochroną anty-DDoS, zdalny rurociąg aktualizacji SSH oraz powiadomienia o incydentach przez `urirun-mail`.
- [Audyt Testów, Ekstrakcja Danych i Autonomiczna Pętla Self-Improvement (Koru Autonomous Guardian)](ARCHITECTURE/SELF_IMPROVEMENT_AND_TEST_HARVESTING.md) (`SELF_IMPROVEMENT_AND_TEST_HARVESTING.md`):
  Audyt luk testowych (w tym 18 widoków bez testów DOM), 3 metody ekstrakcji danych (Runtime Harvester, syntetyczne sondy headless Playwright, telemetria Twinerd) oraz samonaprawcza pętla generowania biletów dla Koru.
- [Architektura Przetrwania w Trybie Krytycznym i Dynamiczne Przełączanie Ruchu (Critical Attack Survival & Traffic Shifter)](ARCHITECTURE/CRITICAL_ATTACK_SURVIVAL_AND_TRAFFIC_SHIFTING.md) (`CRITICAL_ATTACK_SURVIVAL_AND_TRAFFIC_SHIFTING.md`):
  Mechanizm przetrwania zmasowanych ataków (DDoS L7, exploit swarm, Slowloris) – kryptograficzna segregacja ruchu, skierowanie autentycznych sesji SSO do nienaruszonego pasma chronionego (70% rezerwy zasobów) oraz zrzucanie ataków do Tarpitu i Cloudflare Under Attack Mode.
- [Architektura Routingu Domenowego i Separacja Środowisk](ARCHITECTURE/URL_AND_DOMAIN_ROUTING.md) (`URL_AND_DOMAIN_ROUTING.md`):
  Tabela podziału subdomen (`app`, `user`, `api`, `proxy`, `docs`, `status`, `admin`, `pay`), współdzielenie ciasteczek sesyjnych SSO oraz zasady izolacji domen lokalnych (`*.local`) od publicznych (`*.clonerd.com`).
- [Architektura Kontroli Dostępu i Uprawnień Administracyjnych (DSL)](ARCHITECTURE/ACCESS_CONTROL_AND_ENTITLEMENTS.md) (`ACCESS_CONTROL_AND_ENTITLEMENTS.md`):
  Maszyna stanów uprawnień, przepływ uwierzytelniania i płatności, polityka graniczna uprawnień agentów AI w integracjach zewnętrznych (GitHub / Jira guardrails).
- [Standard Licencjonowania Wellmanifest, Polityka Anty-Mining AI i Matryca Decyzyjna (wellmanifest/license)](ARCHITECTURE/LICENSE_POLICY_AND_ANTI_AI_MINING.md) (`LICENSE_POLICY_AND_ANTI_AI_MINING.md`):
  Oficjalne profile licencyjne: Apache 2.0 dla publicznych paczek Pythona vs restrykcyjna licencja komercyjna Anti-AI Mining dla stron WWW, aplikacji webowych i projektów prywatnych z klauzulą TDM Opt-Out (Art. 4 Dyrektywy UE 2019/790).
- [Architektura Izolowanego Bastionu Zarządzania i Autonomicznego Przetrwania Koru](ARCHITECTURE/ISOLATED_MANAGEMENT_CONTROL_PLANE_AND_KORU_SURVIVAL.md) (`ISOLATED_MANAGEMENT_CONTROL_PLANE_AND_KORU_SURVIVAL.md`):
  Topologia Zero-Trust Asymmetric Bastion Control Plane z izolacją węzłów roboczych (brak lateral movement), telemetrią tripwire, natychmiastowym alertowaniem urirun-mail oraz 4-fazową samoobroną i remediacją w czasie rzeczywistym przez silnik Koru.

### 3. Operacyjne Księgi Błędów (`wellmanifest/logs`)

- [Katalog Kodów Błędów Diagnostycznych](../errors/README.md) (`errors/README.md`):
  Procedury naprawcze i kody diagnostyczne:
  - `ERR_INVITE_CODE_INVALID`: Błędny lub brakujący kod zaproszenia od administratora.
  - `ERR_DEMO_DB_RESET_FAILED`: Niepowodzenie resetu bazy sandbox demo.
  - `ERR_AUTH_UNAUTHORIZED`: Brak uprawnień lub wygaśnięcie sesji tożsamości.

### 4. Plany Wdrożeniowe i Backlog Realizacji (`docs/ROADMAP.md`, `docs/PLAN_REALIZACJI.md`)

- [Plan Realizacji Zadań i Backlog Ekosystemu Clonerd/Twinerd](PLAN_REALIZACJI.md) (`PLAN_REALIZACJI.md`):
  Operacyjny backlog i rejestr zadań do wykonania w podziale na 5 kluczowych obszarów: Bezpieczny Bastion 8888 & urirun-mail, Autonomiczny nadzór Koru i brakujące testy, Dynamiczny kalendarz status.clonerd.com z persystencją i SSE, Standard licencyjny wellmanifest/license oraz Utwardzanie binarne PyO3 i obfuskacja AST frontendu.
- [Plan Działań i Sekwencja Wdrożeniowa Ekosystemu Clonerd/Twinerd](ROADMAP.md) (`ROADMAP.md`):
  Szczegółowy audyt stanu bieżącego, harmonogram 5 kolejnych faz wdrożeniowych (Faza 1: Utwardzanie binarne i obfuskacja, Faza 2: Multi-Platform Core & FUSE Fallback, Faza 3: Produkcyjny DRM & Serwer Kluczy, Faza 4: Orkiestracja Kanaryjska Floty, Faza 5: Telemetria Live UI & Tauri v2 Desktop) oraz macierz przypisania zadań do repozytoriów.

<!-- docs:section validation -->
## Weryfikacja

Wszystkie dokumenty w niniejszym katalogu przeszły walidację syntaktyczną oraz formalną weryfikację profilu `wellmanifest.docs/document/v2`:
```bash
./project/governance-check.sh
```

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Rozbieżność między dokumentacją a faktyczną implementacją w repozytoriach wykonawczych (`cluster`, `deployment`, `status-clonerd-com`).
- **Mitygacja:** Zautomatyzowana synchronizacja i wzajemne odsyłacze pomiędzy repozytoriami z weryfikacją w CI/CD.
- **Następny krok:** Włączenie automatycznego generowania schematów OpenAPI i DSL w pipeline dokumentacyjnym.
