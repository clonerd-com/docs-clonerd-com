---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "self_improvement_and_test_harvesting",
  "kind": "service",
  "version": 1,
  "title": "Audyt Testów, Ekstrakcja Danych i Autonomiczna Pętla Self-Improvement (Koru Autonomous Guardian)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-26",
  "source_revision": "b74a1288c1b29a67451296bcf335e236541d8e87",
  "priority": "P1",
  "evidence": [
    "cluster/src/cluster_panel/log_ticket_harvester.py",
    "cluster/tests/test_log_ticket_harvester.py",
    "tests-twin-ux/twin_ux/ddos_twin.py"
  ]
}
---

# Audyt Testów, Ekstrakcja Danych i Autonomiczna Pętla Self-Improvement (Koru Autonomous Guardian)

<!-- docs:section summary -->
## Cel i rezultat

Specyfikacja audytu pokrycia testowego całego ekosystemu Clonerd/Twinerd, identyfikacja luk testowych w poszczególnych widokach i usługach oraz wdrożenie zautomatyzowanej metodyki ekstrakcji sygnałów runtime (błędy, anomalie wydajnościowe, regresje UX). Pozwala to na samoczynne generowanie ticketów w standardzie Wellmanifest i ich automatyczne rozwiązywanie przez autonomicznego agenta Koru (`self-improvement loop`) bez udziału człowieka.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Diagnoza Pokrycia Testowego w Ekosystemie (Stan Bieżący vs Luki)

Przeprowadzony audyt 35 repozytoriów organizacji wykazał następujący stan pokrycia:

| Obszar / Repozytorium | Istniejące Testy | Liczba Testów | Pokrycie | Zidentyfikowane Luki i Białe Plamy |
|:---|:---|:---:|:---:|:---|
| **Klastry & Zarządzanie (`cluster`)** | E2E API, Security, Failover, Harvester | 56 testów (`pytest`) | Wysokie (~85%) | Brak symulacji zrzutu rdzenia (core dump) w środowisku kontenerowym pod obciążeniem pamięci. |
| **Aplikacja Webowa (`app`)** | Kontrakty UI, SSO, OIDC, Integrations View | ~45 testów (`pytest` / `.mjs`) | Średnie (~60%) | **18 widoków w `docs/views/*`** nie posiada testów interakcji DOM i walidacji formularzy (np. `invoices`, `connectors`, `registry`, `billing_address`). |
| **Digital Twin UX & DDoS (`tests-twin-ux`)** | Persony użytkowników (CDP), DDoS flood | 3 duże suity Playwright | Dobre (~70%) | Brak testów niestabilności łącza (jitter 200–500 ms, 10% packet loss) w strumieniu RFB WebSocket. |
| **Silnik Rust (`twinerd`)** | Unit tests modułów guard, net, core | Wbudowane `cargo test` | Początkowe (~50%) | Brak testów integracyjnych weryfikujących montowanie FUSE OverlayFS na systemach z zablokowanym `CAP_SYS_ADMIN`. |
| **Subdomeny SaaS (`admin`, `user`, `status`, `api`)** | Zależne od testów nadrzędnych klastra | Znikome | Niskie (< 20%) | Brak autonomicznych testów jednostkowych w repozytoriach dedykowanych subdomenom (`api-clonerd-com`, `user-clonerd-com`). |

---

### 2. Architektura Pętli Self-Improvement Koru

Pętla samodoskonalenia przekształca surowe anomalie i błędy środowiskowe w zweryfikowane poprawki kodu:

```mermaid
sequenceDiagram
    autonumber
    participant App as Aplikacja / Serwer / Widok
    participant Collector as Harvester & Synthetic Probes
    participant SubLLM as SubLLM Security Triage
    participant Allocator as Wellmanifest Ticket Allocator
    participant Koru as Koru Autonomous Executor
    participant CI as Walidacja E2E & Git PR

    App->>Collector: Błąd 500 / JS Console Error / Zgłoszenie ataku
    Collector->>Collector: Grupowanie i deduplikacja (Fingerprinting)
    Collector->>SubLLM: Przekazanie stacktrace + kontekst widoku
    SubLLM->>SubLLM: Walidacja anty-prompt injection + kategoryzacja (P0-P4)
    SubLLM->>Allocator: Wywołanie ./project/new-ticket.sh z planem E2E
    Allocator->>Allocator: Alokacja gałęzi worktree (np. ticket-1047)
    Allocator->>Koru: Wrzucenie zadania do kolejki (/run/.../koru.sock)
    Koru->>Koru: Generowanie kodu poprawki w worktree
    Koru->>CI: Uruchomienie wygenerowanego testu e2e_test_plan
    CI-->>Koru: Wynik: 100% PASS
    Koru->>CI: Push branch, utworzenie i scalenie PR do main
```

---

### 3. Trzy Metody Ekstrakcji Danych do Tworzenia Ticketów

#### Metoda A: Runtime Log & Error Harvester (`cluster_panel.log_ticket_harvester`)
- Ciągłe skanowanie strumieni logów z kontenerów Caddy, FastAPI, PyO3 i jądra Linuksa w czasie rzeczywistym.
- Kategoryzacja w ścisłej hierarchii:
  1. `🔴 CYBERATTACK (P0)`: Próby LFI/Path traversal, SQLi, Prompt Injection w SubLLM, ataki brute-force.
  2. `🚨 URGENT (P1)`: Outage bazy danych PostgreSQL/SQLite, błędy OOM jądra, bramki 502/503.
  3. `🟠 BUG (P2)`: Nieobsłużone wyjątki Pythona (`Traceback`), błędy parsowania JSON.
  4. `🔵 FEATURE (P3)`: Błędy 404 (odwołania do brakujących tras API lub widoków).
  5. `🟣 SERVICES (P4)`: Ostrzeżenia o wygasaniu certyfikatów SSL, opóźnienia zadań cron.

#### Metoda B: Syntetyczne Sondy Zdrowia Widoków (Synthetic Headless View Probes)
- Autonomiczny demon Playwright co 15 minut uruchamia bezgłową przeglądarkę i odwiedza wszystkie zdefiniowane widoki (`docs/views/*.md`):
  - Sprawdza konsolę przeglądarki pod kątem błędów JavaScript (`Uncaught TypeError`, `SyntaxError`).
  - Mierzy czas renderowania widoku (Time to Interactive - TTI). Jeżeli TTI > 500 ms, generowany jest bilet optymalizacyjny `BUG (P2)` z profilem CDP Performance.
  - Wykonuje migawkę DOM i porównuje układ elementów (Visual Regression Detection).

#### Metoda C: Monitor Telemetrii i Spadków Wydajności Silnika Twinerd
- Moduł `twinerd-net` raportuje co 5 sekund metryki sesji noVNC:
  - Spadek klatek (FPS drop < 15 fps).
  - Wzrost opóźnienia RTT powyżej 150 ms.
  - Odrzucone pakiety WebSocket.
- Przekroczenie progów alarmowych automatycznie tworzy bilet z rekomendacją optymalizacji alokacji buforów TCP i parametrów kompresji zlib/tight.

---

### 4. Format Automatycznie Generowanego Ticketu dla Koru

Każdy zidentyfikowany problem jest wzbogacany o gotowy plan testowy i wskazówkę naprawczą:

```json
{
  "ticket_id": "AUTO-HARVEST-8841",
  "priority": "BUG",
  "priority_rank": 2,
  "category": "VIEW_DOM_EXCEPTION",
  "title": "Naprawa błędu TypeError przy renderowaniu widoku connectors",
  "target_module": "web/views/connectors.js",
  "root_cause": "Odwołanie do connector.config.auth_type przy pustej konfiguracji wstępnej.",
  "fix_strategy": "Użyć bezpiecznego odczytu właściwości (optional chaining: connector?.config?.auth_type ?? 'none').",
  "e2e_test_plan": {
    "test_file": "app/tests/test_connectors_view_resilience.py",
    "scenario": "Otwarcie widoku connectors z pustym rekordem w bazie demo.sqlite3. Asercja: brak błędów w konsoli JS, obecność elementu #connectors-list."
  },
  "koru_tasks": [
    {"id": "t1", "phase": "e2e_test", "title": "Utwórz test reprodukujący błąd"},
    {"id": "t2", "phase": "implementation", "title": "Wprowadź poprawkę optional chaining w connectors.js"},
    {"id": "t3", "phase": "validation", "title": "Uruchom pytest app/tests i potwierdź wynik PASS"}
  ]
}
```

<!-- docs:section validation -->
## Weryfikacja

Działanie silnika harvestera i pętli Koru jest weryfikowane zestawem dedykowanych testów w `cluster`:
```bash
PYTHONPATH=src pytest tests/test_log_ticket_harvester.py
```
Wynik potwierdza:
- Poprawną klasyfikację priorytetów (CYBERATTACK -> URGENT -> BUG -> FEATURE -> SERVICES).
- Deduplikację powtarzających się logów.
- Prawidłowe generowanie kodu testów reprodukcyjnych i eksport do formatu Planfile.

<!-- docs:section risks -->
## Ryzyka i zalecenia

- **Ryzyko:** Pętla samonaprawcza może wpaść w pętlę nieskończoną, jeżeli automatycznie wygenerowany test nie odzwierciedla rzeczywistego błędu.
- **Mitygacja:** Koru posiada sztywny limit maksymalnie 3 prób naprawy danego biletu. W przypadku trzeciego niepowodzenia bilet otrzymuje status `ESCALATE_TO_HUMAN`.
