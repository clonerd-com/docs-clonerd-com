# Plan Działań i Sekwencja Wdrożeniowa Ekosystemu Clonerd/Twinerd (Master Roadmap & Execution Plan)

<!-- docs:section summary -->
## Cel i rezultat

Kompleksowy audyt stanu ekosystemu oraz usystematyzowany, sekwencyjny plan wdrożeniowy (krok po kroku) dla platformy Clonerd / Twinerd. Dokument definiuje kluczowe obszary prac pozostałych do wykonania przed docelową dystrybucją komercyjną on-premise oraz skalowaniem chmurowym SaaS: kompilację bibliotek PyO3 `.so`, automatyzację obfuskacji frontendu, uniwersalne sterowniki wirtualizacji (Linux FUSE, Windows Hyper-V, macOS), scentralizowaną infrastrukturę licencjonowania DRM oraz orkiestrację kanaryjską floty.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Diagnoza Stanu Bieżącego (Co zostało ukończone)

W ostatnich cyklach zrealizowano kluczowe fundamenty technologiczne:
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
- **Pełne uruchomienie produkcji w Hiszpanii (`31.70.143.182`)**: Wszystkie 10 publicznych domen (`clonerd.com`, `www.clonerd.com`, `app`, `api`, `pay`, `docs`, `status`, `get`, `sh`, `admin`) odpowiada kodem HTTP 200 OK z automatycznym TLS Let's Encrypt i proxy Caddy.
- **Naprawa i konteneryzacja bramki płatności `pay-clonerd-com`**: Wygenerowanie dedykowanego obrazu z biblioteką `cryptography` i zintegrowanie w `deployment/compose.yml`.
- **Zdalny updater węzłów i powiadomienia UriRun Mail**: Skrypt `cluster/scripts/update-node-remote.sh` z bezpiecznym push przez SSH oraz automatyczne alertowanie telemetryczne o wdrożeniach i incydentach przez `cluster/scripts/notify-urirun-email.py`.
- **Natywny silnik Twinerd w Rust**: Utworzenie modularnego workspace `twinerd`, kompilacja binarek release ELF z pełnym strippingiem symboli (`strip = true`), obsługa parowania urządzeń CLI (RFC 8628 Device Flow) oraz utworzenie prywatnego repozytorium na GitHub (`https://github.com/clonerd-com/twinerd`).
- **Samodzielny pakiet zarządzania tożsamościami `clonerd-accounts`**: Wyodrębnienie skanowania i wstrzykiwania poświadczeń deweloperskich do niezależnej biblioteki z adapterami dla Twinerd i Clonerd.
- **Harmonizacja i publikacja standardów `wellmanifest/*`**:
  - `wellmanifest/license`: Standard anty-miningowy AI i klauzula TDM Opt-Out dla Tomasza Sapletty Prototypowanie.pl.
  - `wellmanifest/deployment`: Asymetryczny bastion Zero-Trust i 5-etapowy bezpieczny rurociąg wdrożeń.
  - `wellmanifest/twin-lifecycle`: Natywny runtime Rust, izolacja OverlayFS CoW i strażnik C-ABI `libtwinerd_guard.so`.
  - `wellmanifest/status`: 53-tygodniowy kalendarz roczny, separacja wektorów DDoS (`ddos_mitigation`) i walidator JSON.
  - `wellmanifest/repair-lifecycle`: Autonomiczna samonaprawa Koru w czasie rzeczywistym i shunting wektorów ataku do tarpitu.
- **Dwusilnikowy wybór w UI (`app.clonerd.com`)**: Użytkownik ma bezpośrednią możliwość wyboru silnika `⚡ Twinerd (Rust Native Core)` lub `🐳 Clonerd (Standard Engine)`.
- **Autonomiczny nadzór Koru**: Dedykowany demon orkiestracji biletów aktywny na gnieździe `/run/user/1000/koru-autopilot-clonerd.sock`.
- **Wszystkie testy klastra**: 100% zielonych wyników w `cluster/tests`.

---

### 2. Sekwencja Wdrożeniowa (5 Kolejnych Faz)

Poniższa sekwencja definiuje chronologiczny harmonogram prac w poszczególnych komponentach systemu:

```mermaid
flowchart TD
    subgraph FAZA1["Faza 1: Utwardzanie Binarne i Pipeline Obfuskacji"]
        F1_1["PyO3: Konwersja krytycznych modułów Python do .so"]
        F1_2["Automatyzacja obfuskacji AST frontend w procesie release"]
        F1_3["Weryfikacja integralności SRI i polityka CSP nonce"]
    end

    subgraph FAZA2["Faza 2: Multi-Platform Core & FUSE Fallback"]
        F2_1["Linux: Sterownik unprivileged FUSE OverlayFS"]
        F2_2["Windows: Adapter mikrowm Hyper-V / WSL2 vGPU"]
        F2_3["macOS: Integracja Apple Virtualization Framework"]
    end

    subgraph FAZA3["Faza 3: Produkcyjny DRM & Serwer Kluczy Licencyjnych"]
        F3_1["Serwis wydawania licencji: license.clonerd.com (Ed25519)"]
        F3_2["Weryfikacja hardware-digest w twinerd-guard (< 0.5 ms)"]
        F3_3["72h offline grace buffer z monotonicznym zegarem RTC"]
    end

    subgraph FAZA4["Faza 4: Orkiestracja Kanaryjska Floty & Multi-Region"]
        F4_1["Kroczący rollout kanaryjski (Frankfurt -> Warszawa -> Hiszpania -> US)"]
        F4_2["Automatyczne migawki baz tenantów przed upgrade"]
        F4_3["Autonomiczny demon CIS Linux Benchmark"]
    end

    subgraph FAZA5["Faza 5: Telemetria Live UI & Natywna Aplikacja Desktopowa"]
        F5_1["Widget WebSocket live FPS/RAM/lag w panelu webowym"]
        F5_2["Konteneryzowany build aplikacji desktopowej (Tauri v2 + Rust)"]
        F5_3["Testy obciążeniowe klastra: 10 000 równoległych bliźniaków"]
    end

    FAZA1 --> FAZA2
    FAZA2 --> FAZA3
    FAZA3 --> FAZA4
    FAZA4 --> FAZA5
```

---

### 3. Szczegółowy Zakres Prac w Podziale na Zadania

#### Faza 1: Utwardzanie Binarne i Pipeline Obfuskacji (Prio: P1)
1. **Moduły PyO3 dla serwisów Python**:
   - Sklasyfikowanie logiki biznesowej w `cluster`, `api`, `partner` i `vncguard`.
   - Zastąpienie newralgicznych plików `.py` skompilowanymi modułami natywnymi `.so` (Linux) / `.pyd` (Windows) z użyciem `pyo3` i `maturin`.
   - Rezultat: Całkowita eliminacja jawnego kodu źródłowego na węzłach on-premise klienta.
2. **Automatyczny proces obfuskacji JS przed packagingiem**:
   - Wpięcie skryptu `scripts/obfuscate_frontend.py` do procedury `make pack` / `npm run build`.
   - Konwersja AST (Control Flow Flattening, tablice RC4, zamrażanie pętli `debugger;`).
   - Generowanie haszy Subresource Integrity (`integrity="sha384-..."`) w szablonach HTML.

#### Faza 2: Multi-Platform Core & FUSE Fallback (Prio: P1)
1. **Sterownik unprivileged FUSE OverlayFS (`twinerd-core`)**:
   - Umożliwienie bezkorzennego (rootless) klonowania maszyn na środowiskach współdzielonych bez flagi `CAP_SYS_ADMIN`.
   - Automatyczny fallback do implementacji FUSE lub hardlink-cow przy braku wsparcia kernela.
2. **Wsparcie dla systemów Windows i macOS**:
   - Adapter Windows: Komunikacja z usługą Hyper-V Compute Host Service i izolacja stacji roboczej dewelopera.
   - Adapter macOS: Wykorzystanie natywnej biblioteki `Virtualization.framework` z optymalizacją pod procesory Apple Silicon.

#### Faza 3: Produkcyjny DRM & Serwer Kluczy Licencyjnych (Prio: P1)
1. **Centralny Generator Licencji (`license.clonerd.com` / `pay-clonerd-com`)**:
   - Wdrożenie endpointu generującego podpisane pliki `license.key` z datą ważności, pulą maszyn wirtualnych i powiązanym fingerprintem sprzętowym.
2. **Kryptograficzny Moduł Węzła (`twinerd-guard`)**:
   - Sprawdzanie podpisu Ed25519 przy starcie w czasie poniżej **0.5 ms**.
   - Obsługa 72-godzinnego bufora tolerancji offline z zabezpieczeniem przed cofaniem czasu w systemie operacyjnym.
3. **Prywatny audyt i signing binarów**:
   - Podpisywanie binarów kluczem certyfikowanym organizacji (Authenticode dla Windows, GPG dla repozytoriów deb/rpm).

#### Faza 4: Orkiestracja Kanaryjska Floty & Multi-Region (Prio: P2)
1. **Zarządzanie Wdrożeniem Kanaryjskim (Canary Deployment)**:
   - Rozszerzenie panelu `http://127.0.0.1:8888` o automatyczne wdrażanie progresywne (np. 10% ruchu -> weryfikacja metryk 10 min -> 100% rollout).
2. **Automatyczne kopie zapasowe baz tenantów**:
   - Wykonywanie migawek WAL baz SQLite/Postgres i asynchroniczna replikacja do zewnętrznego magazynu S3/MinIO przed wykonaniem jakiejkolwiek procedury `safe-upgrade`.
3. **Autonomiczny audyt CIS Linux Benchmark**:
   - Cykliczny skan konfiguracji jądra, uprawnień katalogów i reguł `iptables` z automatyczną remediacją niezgodności.

#### Faza 5: Telemetria Live UI & Natywna Aplikacja Desktopowa (Prio: P2)
1. **Widget Telemetrii w Czasie Rzeczywistym (`app.clonerd.com`)**:
   - Dodanie wskaźników strumieniowania noVNC: FPS, bitrate, jitter połączenia, opóźnienie dekodowania oraz zużycie pamięci RAM silnika Twinerd.
2. **Aplikacja Desktopowa (Tauri v2 + Rust)**:
   - Zastąpienie Electrona lżejszą powłoką natywną Tauri w repozytorium `desktop-clonerd-com`.
3. **Rygorystyczne testy skalowalności**:
   - Przeprowadzenie benchmarku 10 000 jednocześnie uruchomionych sesji cyfrowych bliźniaków z raportem czasu tworzenia i utylizacji pamięci.

---

### 4. Tabela Zadań i Przypisanie do Repozytoriów

| Zadanie | Komponent / Repozytorium | Priorytet | Zależność | Oczekiwany Rezultat |
|:---|:---|:---:|:---|:---|
| **ZAD-01** | `twinerd` / `scripts` | **P1** | - | Skrypt `obfuscate_frontend.py` w pipeline wydania |
| **ZAD-02** | `api-clonerd-com` / `twinerd` | **P1** | ZAD-01 | Biblioteki `.so` kompilowane przez PyO3/Maturin |
| **ZAD-03** | `twinerd/twinerd-core` | **P1** | - | FUSE OverlayFS driver dla środowisk rootless |
| **ZAD-04** | `pay-clonerd-com` / `user` | **P1** | - | Endpoint wydawania licencji `license.clonerd.com` |
| **ZAD-05** | `twinerd/twinerd-guard` | **P1** | ZAD-04 | Walidacja licencji Ed25519 i 72h offline buffer |
| **ZAD-06** | `cluster` | **P2** | - | Wdrożenie kanaryjskie (Canary Stage Rollout) |
| **ZAD-07** | `app` | **P2** | ZAD-01 | Widget metryk wydajności Twinerd w czasie rzeczywistym |
| **ZAD-08** | `desktop-clonerd-com` | **P3** | ZAD-02 | Migracja do natywnego Tauri v2 (Rust desktop) |

<!-- docs:section validation -->
## Weryfikacja

Gotowość i zgodność planu wdrożeniowego podlega weryfikacji w oparciu o:
1. Formalną walidację schematu `wellmanifest.docs/document/v2`:
   ```bash
   ./project/governance-check.sh
   ```
2. Monitorowanie statusu ticketów w Planfile oraz Koru queue:
   ```bash
   planfile status
   ```

<!-- docs:section risks -->
## Ryzyka i zalecenia

- **Ryzyko:** Przekompilowanie modułów do `.so` za pomocą PyO3 może utrudnić lokalne debugowanie w trakcie szybkiego prototypowania.
- **Mitygacja:** Utrzymanie flagi środowiskowej `DEV_UNCOMPILED_FALLBACK=1` w środowiskach lokalnych deweloperów (`*.local`), z wymuszeniem binarów `.so` wyłącznie w buildach produkcyjnych (`RELEASE_CHANNEL=production`).
