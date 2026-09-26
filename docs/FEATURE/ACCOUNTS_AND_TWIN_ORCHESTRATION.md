---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "accounts_and_twin_orchestration_feature",
  "kind": "feature",
  "version": 1,
  "title": "Orkiestracja Silników Twinerd i Clonerd z Samodzielnym Pakietem clonerd-accounts",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-26",
  "source_revision": "fc2813ffc2813ffc2813ffc2813ffc2813ffc2813f",
  "priority": "P1",
  "evidence": ["docs/FEATURE/TWINERD_RUST_CORE.md", "docs/ARCHITECTURE/SECURITY_AND_ANTI_TAMPER.md"]
}
---

# Orkiestracja Silników Twinerd i Clonerd z Samodzielnym Pakietem clonerd-accounts

<!-- docs:section summary -->
## Cel i rezultat

Kompletny przewodnik architektoniczny i operacyjny po ekosystemie wirtualizacji stacji roboczych:
1. **Wyodrębnienie modułu poświadczeń**: Wydzielenie nadmiarowych funkcji z monolitów do niezależnego pakietu `clonerd-accounts` ([github.com/clonerd-com/clonerd-accounts](https://github.com/clonerd-com/clonerd-accounts)), który odpowiada za bezstratne skanowanie kluczy API, tokenów OAuth i profili chmurowych na stacji roboczej oraz ich adaptacyjne wstrzykiwanie do silników wykonawczych.
2. **Porównanie silników klonowania**: Wyjaśnienie zdolności replikacyjnych silnika natywnego **⚡ Twinerd (Rust)** względem klasycznego **🐳 Clonerd (Python/Docker)** — Twinerd w pełni realizuje klonowanie stacji roboczej z zachowaniem izolacji procesów, osiągając przy tym subsekundowy czas CoW (<0.85s vs 45-120s) i wsparcie dla wirtualnych buforów GPU/noVNC.
3. **Praktyczny podręcznik użytkownika**: Przykłady poleceń CLI, scenariusze migracji i integracji z platformą chmurową.

<!-- docs:section details -->
## Zakres i rozwiązanie

---

### 1. Zdolności Replikacyjne: Czy Twinerd w pełni zastępuje Clonerd?

**Tak.** Silnik Twinerd w języku Rust został zaprojektowany jako bezpośredni następca i natywna ewolucja silnika Clonerd. Realizuje wszystkie zadania replikacji środowiska deweloperskiego:

| Funkcjonalność | Clonerd (Python / Docker) | Twinerd (Natywny Rust Workspace) |
| :--- | :--- | :--- |
| **Klonowanie plików i stanu** | Kopiowanie `tar` / `rsync` lub montowanie wolumenów Docker | **Zero-Copy CoW Snapshotting** (OverlayFS / FUSE / APFS clonefile / Hyper-V differencing VHDX) |
| **Czas gotowości bliźniaka** | 45.2 s – 120.0 s (narzut kontenera i I/O dysku) | **0.84 s** (błyskawiczne utworzenie warstwy CoW) |
| **Zdalny pulpit i GUI** | Dockerized X11 + x11vnc + Python WebSockets | **Natywne wirtualne ekrany** (`twinerd-display`: Xvfb/DRM, Windows IddCx, macOS CGVirtualDisplay) |
| **Enkodowanie wideo** | Programowe libvpx / x264 (wysokie obciążenie CPU) | **Sprzętowe akceleratory GPU** (`twinerd-encoder`: NVENC, Intel/AMD VAAPI, Apple VideoToolbox) |
| **Zarządzanie kontami** | Zaszyte wewnątrz klienta monolitycznego | **Niezależny pakiet `clonerd-accounts`** z adapterami dla obu silników |
| **Zużycie zasobów** | ~450 MB RAM na instancję | **~18 MB RAM** (monolityczny binarny plik ELF bez symboli) |
| **Ochrona własności (IP)** | Jawne skrypty `.py` (łatwa dekompilacja) | **Obfuskacja AST, stripped ELF, Anti-Debug PTRACE_TRACEME, Ed25519 DRM** |

---

### 2. Architektura Pakietu clonerd-accounts

Pakiet `clonerd-accounts` został wyodrębniony jako w 100% niezależna biblioteka oraz narzędzie CLI:

```
                        ┌─────────────────────────────────┐
                        │      Host Developer Machine     │
                        │    (Zmienne ENV, ~/.config,     │
                        │     ~/.aws, ~/.ssh, gh, itp.)   │
                        └────────────────┬────────────────┘
                                         │
                                         ▼
                        ┌─────────────────────────────────┐
                        │       clonerd-accounts          │
                        │   (Wykrywanie i walidacja)      │
                        └────────┬───────────────┬────────┘
                                 │               │
                     TwinerdAdapter             ClonerdAdapter
                                 │               │
                                 ▼               ▼
                 ┌──────────────────────┐  ┌──────────────────────┐
                 │    ⚡ TWINERD         │  │    🐳 CLONERD        │
                 │   - .env             │  │   - clonerd_secrets  │
                 │   - .twinerd_        │  │     .env             │
                 │     accounts.json    │  │   - docker env mount │
                 └──────────────────────┘  └──────────────────────┘
```

#### Obsługiwane Poświadczenia
- **OpenAI**: `OPENAI_API_KEY`, organizacja, profile `~/.config/openai`.
- **Anthropic**: `ANTHROPIC_API_KEY`.
- **Google Gemini**: `GEMINI_API_KEY`.
- **GitHub**: Tokeny PAT i OAuth (`GITHUB_TOKEN`, `GH_TOKEN`, `~/.config/gh/hosts.yml`).
- **AWS**: Klucze dostępu (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `~/.aws/credentials`).
- **Hugging Face**: `HF_TOKEN`.
- **Mistral & xAI**: `MISTRAL_API_KEY`, `XAI_API_KEY`.

---

### 3. Instrukcja Użycia: Krok po Kroku

#### Scenariusz A: Wykorzystanie Samodzielnego CLI `clonerd-accounts`

##### 1. Instalacja pakietu
```bash
git clone git@github.com:clonerd-com/clonerd-accounts.git
cd clonerd-accounts
pip install -e .
```

##### 2. Skanowanie stacji roboczej
```bash
# Podsumowanie w konsoli
clonerd-accounts scan

# Eksport do formatu JSON bez maskowania tokenów
clonerd-accounts scan --json --unmask > /tmp/host_accounts.json
```

##### 3. Wstrzyknięcie kont do środowiska Twinerd
```bash
# Wygenerowanie .env oraz .twinerd_accounts.json w piaskownicy bliźniaka
clonerd-accounts inject --target twinerd --dest /tmp/clonerd-twins/twin-alpha
```

##### 4. Wstrzyknięcie kont do kontenera Clonerd
```bash
# Wygenerowanie clonerd_secrets.env gotowego do podpięcia w docker-compose
clonerd-accounts inject --target clonerd --dest /tmp/clonerd-containers/session-01
```

---

#### Scenariusz B: Wykorzystanie Ujednoliconej Powłoki `clonerd` CLI

Ujednolicone narzędzie `clonerd` automatycznie integruje `clonerd-accounts` i wystawia skróty w podkomendzie `accounts`:

```bash
# Wykrywanie kont na maszynie
clonerd accounts discover

# Skanowanie alternatywnego profilu domowego
clonerd accounts discover --home /home/developer_alt

# Bezpośrednie wstrzyknięcie do Twinerd
clonerd accounts inject --target twinerd --dest /tmp/clonerd-twins/twin-alpha

# Bezpośrednie wstrzyknięcie do klasycznego Clonerd
clonerd accounts inject --target clonerd --dest /opt/clonerd/data
```

---

#### Scenariusz C: Tworzenie i Uruchamianie Bliźniaka w ⚡ Twinerd

```bash
# 1. Błyskawiczne sklonowanie katalogu projektu przy pomocy CoW
twinerd clone \
  --source /home/tom/workspace \
  --target /tmp/clonerd-twins/twin-alpha \
  --inject-accounts

# 2. Uruchomienie wirtualnego bufora graficznego 1080p @ 60 FPS
twinerd display start --resolution 1920x1080 --fps 60

# 3. Połączenie urządzenia z chmurą Clonerd Console (RFC 8628 Device Flow)
twinerd device link --url https://app.clonerd.com --offline-lease

# 4. Sprawdzenie statusu cyfrowego bliźniaka
twinerd device status
```

---

#### Scenariusz D: Tworzenie i Uruchamianie Bliźniaka w 🐳 Clonerd

```bash
# 1. Przygotowanie poświadczeń
clonerd-accounts inject --target clonerd --dest ./deploy

# 2. Start kontenerowego środowiska z wstrzykniętymi sekretami
clonerd core start --env-file ./deploy/clonerd_secrets.env

# 3. Weryfikacja mostka VNC i usług API
clonerd vnc status
clonerd api health
```

---

### 4. Bezpieczeństwo i Izolacja Danych

1. **Restrykcyjne Uprawnienia Plików**: Pliki `.env` oraz `.twinerd_accounts.json` generowane są w docelowym folderze ze stałym trybem `0600` (`-rw-------`), uniemożliwiając odczyt przez procesy innych użytkowników w systemie.
2. **Klonowanie Jednokierunkowe**: Żadne operacje modyfikacji kluczy ani plików wewnątrz cyfrowego bliźniaka nie propagują się z powrotem do środowiska gospodarza (`host`).
3. **Monotoniczny Bufor Offline 72h**: Węzły Twinerd weryfikują podpisane tokeny licencyjne Ed25519 z mechanizmem wykrywania cofania zegara systemowego (rollback defense).
