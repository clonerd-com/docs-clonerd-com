---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "ecosystem_roadmap_and_execution_plan",
  "kind": "information",
  "version": 1,
  "title": "Plan Działań i Sekwencja Wdrożeniowa Ekosystemu Clonerd/Twinerd (Master Roadmap & Execution Plan)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-26",
  "source_revision": "f7e95dc012a67e45698bcf335e236541d8e87311",
  "priority": "P1",
  "evidence": [
    "docs/ARCHITECTURE/SECURITY_AND_ANTI_TAMPER.md",
    "docs/FEATURE/TWINERD_RUST_CORE.md",
    "docs/FEATURE/CLUSTER_FLEET_MANAGER.md"
  ]
}
---

# Plan Działań i Sekwencja Wdrożeniowa Ekosystemu Clonerd/Twinerd (Master Roadmap & Execution Plan)

<!-- docs:section summary -->
## Cel i rezultat

Kompleksowy audyt stanu ekosystemu oraz usystematyzowany, sekwencyjny plan wdrożeniowy (krok po kroku) dla platformy Clonerd / Twinerd. Dokument definiuje kluczowe obszary prac pozostałych do wykonania przed docelową dystrybucją komercyjną on-premise oraz skalowaniem chmurowym SaaS: kompilację bibliotek PyO3 `.so`, automatyzację obfuskacji frontendu, uniwersalne sterowniki wirtualizacji (Linux FUSE, Windows Hyper-V, macOS), scentralizowaną infrastrukturę licencjonowania DRM oraz orkiestrację kanaryjską floty.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Diagnoza Stanu Bieżącego (Co zostało ukończone)

W ostatnich cyklach zrealizowano kluczowe fundamenty technologiczne:
- **Aktualizacja produkcji w Hiszpanii (`vps-eu-spain`)**: Sukces bezpiecznego wdrożenia (`maint_1790405344_vps-eu-spain`) w 25.82 s z zerowym przestojem i 100% weryfikacją E2E.
- **Natywny silnik Twinerd w Rust**: Utworzenie modularnego workspace `twinerd`, kompilacja binarek release ELF z pełnym strippingiem symboli (`strip = true`), obsługa parowania urządzeń CLI (RFC 8628 Device Flow) oraz utworzenie prywatnego repozytorium na GitHub (`https://github.com/clonerd-com/twinerd`).
- **Dwusilnikowy wybór w UI (`app.clonerd.com`)**: Użytkownik ma bezpośrednią możliwość wyboru silnika `⚡ Twinerd (Rust Native Core)` lub `🐳 Clonerd (Standard Engine)`.
- **Architektura anty-tamper**: 4-warstwowa specyfikacja ochrony kodu przed dekompilacją i kradzieżą on-premise udokumentowana w standardzie `wellmanifest/docs`.
- **Autonomiczny nadzór Koru**: Dedykowany demon orkiestracji biletów aktywny na gnieździe `/run/user/1000/koru-autopilot-clonerd.sock`.
- **Wszystkie 56 testów klastra**: 100% zielonych wyników w `cluster/tests`.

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
