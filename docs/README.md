# Centralny Katalog Dokumentacji Ekosystemu Clonerd

Dokumentacja techniczna, architektoniczna i wdrożeniowa ekosystemu Clonerd zgodna ze standardem `wellmanifest/docs` (Compact Profile v2, DOCS-009).

## 1. Specyfikacje Funkcjonalne (`docs/FEATURE/`)

- [Panel Zarządzania Flotą Klastrów i Selektywna Migracja Tenantów](FEATURE/CLUSTER_FLEET_MANAGER.md) — orkiestracja wieloregionalnych klastrów, bezprzestojowa migracja tenantów, integracja Cloudflare DNS i audyt CIS Linux Benchmark.
- [Autonomiczny Nadzór i Triage Ticketów (Koru, Planfile i SubLLM)](FEATURE/AUTONOMOUS_TICKET_MANAGEMENT.md) — monitoring logów, bezpieczny SubLLM triage, automatyczna pętla wykonawcza Koru.
- [Publiczny Kalendarz Dostępności (status.clonerd.com)](FEATURE/ANNUAL_UPTIME_CALENDAR.md) — 53-tygodniowy kalendarz roczny w stylu GitHub Contribution Grid z maszynowym API JSON.
- [Bramka Uprawnień Administracyjnych i Paywall (Plan Teams)](FEATURE/ADMIN_ENTITLEMENTS_AND_PAYWALL.md) — bramkowanie funkcji panelu `admin.clonerd.com`, kontrola subskrypcji Teams i izolacja płatności demo.
- [Kod Zaproszenia od Administratora (CLONERD_INVITE_CODE)](FEATURE/ADMIN_INVITE_CODE.md) — brzegowa ochrona rejestracji przed botami i kontrola konsumpcji tokenów LLM.
- [Tryb Demonstracyjny i Automatyczny Reset Bazy Sandbox (demo.sqlite3)](FEATURE/DEMO_MODE_DATABASE.md) — bezpieczne środowisko sandbox bez ryzyka kontaminacji danych produkcyjnych z automatycznym resetem co 60 minut.
- [Aktywacja i Parowanie Urządzeń (RFC 8628 Device Authorization)](FEATURE/DEVICE_ACTIVATION.md) — parowanie stacji roboczych z tożsamością Clonerd w standardzie OAuth 2.0 Device Flow z podpisem Ed25519.
- [Natywny Silnik Cyfrowych Bliźniaków Twinerd w Języku Rust](FEATURE/TWINERD_RUST_CORE.md) — modułowy silnik wirtualizacji o starcie < 0.85s, zero-copy OverlayFS CoW, asynchroniczny mostek RFB/VNC do WebSocket w Tokio.
- [Orkiestracja Silników Twinerd i Clonerd z Pakietem clonerd-accounts](FEATURE/ACCOUNTS_AND_TWIN_ORCHESTRATION.md) — porównanie silników wirtualizacji, wydzielony pakiet poświadczeń `clonerd-accounts` oraz unifikacja CLI.
- [Serwer MCP dla Floty Cyfrowych Bliźniaków Twinerd (mcp-clonerd-com)](FEATURE/MCP_TWINERD_FLEET_SERVER.md) — narzędzia Model Context Protocol (`twinerd_fleet_list`, `twinerd_node_status`, `twinerd_telemetry_get`) dla agentów AI.

## 2. Poprawki Błędów (`docs/BUGFIX/`)

- [Rozwiązanie Błędu Przepełnienia Menu Nawigacyjnego clonerd-nav](BUGFIX/NAVIGATION_DROPDOWN_OVERFLOW.md) — likwidacja horyzontalnego paska przewijania (overflow) na urządzeniach mobilnych i podstronach poprzez dynamiczne szerokości i ścisłe tory siatki CSS grid.

## 3. Procedury i Usługi Operacyjne (`docs/SERVICE/`)

- [Procedura Weryfikacji E2E Subdomen Ekosystemu Clonerd](SERVICE/MULTIDOMAIN_E2E_VERIFICATION.md) — zautomatyzowany skrypt `check-multidomain-e2e.py` sprawdzający 10/10 subdomen publicznych, statusy HTTP 200 OK oraz integralność DOM.

## 4. Architektura i Projekcje Sieciowe (`docs/ARCHITECTURE/`)

- [Wielowarstwowa Architektura Zabezpieczeń i Ochrona przed Kopiowaniem](ARCHITECTURE/SECURITY_AND_ANTI_TAMPER.md) — obfuskacja AST, stripped ELF, Anti-Debug i Ed25519 DRM.
- [Architektura Produkcyjna Klastra EU-Spain i Asymetryczny Bastion Zero-Trust](ARCHITECTURE/PRODUCTION_CLUSTER_DEPLOYMENT_AND_ZERO_TRUST.md) — topologia wdrożenia VPS EU-Spain (`31.70.143.182`), Caddy TLS, urirun-mail.
- [Audyt Testów, Ekstrakcja Danych i Autonomiczna Pętla Self-Improvement](ARCHITECTURE/SELF_IMPROVEMENT_AND_TEST_HARVESTING.md) — log ticket harvester, syntetyczne sondy i pętla samonaprawy Koru.
- [Architektura Przetrwania w Trybie Krytycznym i Dynamiczne Przełączanie Ruchu](ARCHITECTURE/CRITICAL_ATTACK_SURVIVAL_AND_TRAFFIC_SHIFTING.md) — ochrona anty-DDoS, pasmo chronione dla sesji SSO, Cloudflare Under Attack Mode.
- [Architektura Routingu Domenowego i Separacja Środowisk](ARCHITECTURE/URL_AND_DOMAIN_ROUTING.md) — routing subdomen, współdzielenie sesji SSO i zasady izolacji `*.local`.
- [Architektura Kontroli Dostępu i Uprawnień Administracyjnych (DSL)](ARCHITECTURE/ACCESS_CONTROL_AND_ENTITLEMENTS.md) — maszyna stanów uprawnień, przepływ płatności i guardraile dla agentów AI.
- [Standard Licencjonowania Wellmanifest i Polityka Anty-Mining AI](ARCHITECTURE/LICENSE_POLICY_AND_ANTI_AI_MINING.md) — profile licencyjne, TDM Opt-Out (Art. 4 Dyrektywy UE 2019/790).
- [Architektura Izolowanego Bastionu Zarządzania i Autonomicznego Przetrwania Koru](ARCHITECTURE/ISOLATED_MANAGEMENT_CONTROL_PLANE_AND_KORU_SURVIVAL.md) — Zero-Trust Control Plane z izolacją węzłów roboczych.

## 5. Plany Operacyjne i Rejestry

- [Plan Realizacji Zadań i Backlog Ekosystemu Clonerd/Twinerd](PLAN_REALIZACJI.md) — operacyjny rejestr zadań, statusy komponentów i kamienie milowe.
- [Plan Działań i Sekwencja Wdrożeniowa Ekosystemu Clonerd/Twinerd](ROADMAP.md) — harmonogram kolejnych faz rozwojowych (Fazy 1–5).
- [Zunifikowana Mapa Menu, Kontekstów i Akcji Clonerd](MENU_AND_ACTIONS.md) — mapa menu i akcji CQRS.
- [Katalog Procedur i Procesów Systemowych Clonerd (`proc://`)](PROCESSES.md) — kompletny rejestr 34 procedur operacyjnych platformy.
- [Katalog Kodów Błędów Diagnostycznych](../errors/README.md) — procedury naprawcze i kody błędów standardu logs.

## Przewodniki operacyjne

- [Logi operacyjne clonerd-com/docs-clonerd-com](SERVICE/LOGGING_GUIDE.md)
- [Dokumentacja operacyjna clonerd-com/docs-clonerd-com](SERVICE/DOCUMENTATION_GUIDE.md)
- [Ponowne wykorzystanie kodu clonerd-com/docs-clonerd-com](SERVICE/REUSE_GUIDE.md)
- [Podręcznik operatora clonerd-com/docs-clonerd-com](SERVICE/USER_MANUAL.md)
