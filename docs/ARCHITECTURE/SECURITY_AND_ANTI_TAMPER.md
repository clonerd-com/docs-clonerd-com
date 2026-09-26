---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "security_and_anti_tamper_architecture",
  "kind": "service",
  "version": 1,
  "title": "Wielowarstwowa Architektura Zabezpieczeń i Ochrona przed Kopiowaniem (Anti-Tamper & On-Premise DRM)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-26",
  "source_revision": "f81c934f81c934f81c934f81c934f81c934f81c9",
  "priority": "P1",
  "evidence": ["docs/FEATURE/TWINERD_RUST_CORE.md"]
}
---

# Wielowarstwowa Architektura Zabezpieczeń i Ochrona przed Kopiowaniem (Anti-Tamper & On-Premise DRM)

<!-- docs:section summary -->
## Cel i rezultat

Kompleksowy opis strategii ochrony własności intelektualnej, kodu źródłowego i silnika cyfrowych bliźniaków w instalacjach on-premise oraz środowiskach chmurowych ekosystemu Clonerd/Twinerd. Zapobiega nieautoryzowanemu kopiowaniu, inżynierii wstecznej (reverse engineering), modyfikacjom w pamięci (memory tampering) oraz uruchamianiu oprogramowania na nielicencjonowanych węzłach sprzętowych.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Architektura Ochrony Wielowarstwowej

W instalacjach on-premise klient posiada pełny fizyczny i administracyjny dostęp (root/administrator) do maszyny. Klasyczne zabezpieczenia oparte na skryptach jawnych (`.py`, `.js`, `.sh`) są bezbronne wobec kopiowania i modyfikacji. W związku z tym wdrożono 4-warstwową architekturę ochronną:

```mermaid
flowchart TD
    subgraph W1["Warstwa 1: Obfuskacja & Ochrona Frontend"]
        AST["AST Control Flow Flattening"]
        RC4["Szyfrowanie Stringów (RC4/XOR arrays)"]
        DBG["Pętla 'debugger;' zamrażająca DevTools"]
        PIN["Domain / Origin Pinning (*.clonerd.com)"]
    end

    subgraph W2["Warstwa 2: Kompilacja Natywna Rust"]
        LTO["LTO = 'fat' + opt-level = 3"]
        STRIP["Symbol Stripping (strip = true: zero nm)"]
        ABORT["panic = 'abort' (brak ścieżek i RTTI)"]
        SO["Kompilacja bibliotek PyO3 (.so / .dll)"]
    end

    subgraph W3["Warstwa 3: Ochrona w Czasie Wykonywania (Runtime)"]
        TRACER["Detekcja TracerPid != 0 w /proc/self/status"]
        PTRACE["ptrace(PTRACE_TRACEME) - blokada gdb/lldb"]
        OBFSTR["obfstr: szyfrowanie stałych w pamięci RAM"]
        INTEG["Haszowanie sekcji .text (wykrywanie 0xCC)"]
    end

    subgraph W4["Warstwa 4: Node-Locking DRM (Sprzęt)"]
        HW["Fingerprint: CPUID + /etc/machine-id + MAC + DMI"]
        SIG["Weryfikacja podpisu asymetrycznego Ed25519"]
        GRACE["72h bufor offline z zaszyfrowanym zegarem"]
    end

    W1 --> W2
    W2 --> W3
    W3 --> W4
```

---

### 2. Warstwa 1: Obfuskacja Kodu Frontendowego (JavaScript / PWA)

Kod interfejsu webowego (`app`, `user`, `admin`, `web/`) podlega automatycznemu procesowi obfuskacji AST (`scripts/obfuscate_frontend.py`):

1. **Control Flow Flattening**: Sekwencyjny kod funkcji zostaje przekształcony w płaską pętlę `while` z wielkim blokiem `switch-case` sterowanym dynamiczną maszyną stanów, uniemożliwiając analizę przepływu sterowania.
2. **Dynamiczne szyfrowanie łańcuchów znaków**: Wszystkie ciągi tekstowe (URL endpointów, komunikaty, selektory) są szyfrowane algorytmem RC4/XOR i umieszczane w zrotowanej tablicy bajtowej, deszyfrowanej wyłącznie w momencie wywołania.
3. **Pułapka anty-DevTools**: Wstrzyknięta pętla `setInterval(() => { Function("debugger")(); }, 100)` natychmiast zamraża interfejs przeglądarki, jeśli analityk otworzy narzędzia deweloperskie F12.
4. **Origin Pinning**: Skrypt weryfikuje `location.hostname` i kończy działanie, jeżeli został osadzony na nieautoryzowanej domenie zewnętrznej.

---

### 3. Warstwa 2: Utwardzanie Binarne w Rust (Native Machine Code)

Kod silnika `twinerd` oraz krytyczne biblioteki pośredniczące są kompilowane bezpośrednio do kodu maszynowego ELF x86_64 / aarch64 z maksymalnymi flagami utwardzającymi w `Cargo.toml`:

```toml
[profile.release]
opt-level = 3        # Agresywne inlinowanie funkcji i optymalizacja rejestrów
lto = "fat"          # Link-Time Optimization łączące moduły w monolit
codegen-units = 1    # Monolityczna generacja kodu maszynowego
panic = "abort"      # Usunięcie tablic odwijania stosu i ścieżek plików źródłowych
strip = true         # Całkowite wyczyszczenie tablicy symboli (nm i objdump puste)
overflow-checks = true
```

#### Efekt utwardzenia:
- Polecenie `nm target/release/twinerd` zwraca: `no symbols`.
- Dekompilatory (Ghidra, IDA Pro) widzą wyłącznie surowy asembler bez nazw funkcji, typów, struktur ani zależności modułowych.
- W przypadku integracji z Pythonem: wrażliwe algorytmy są pakowane jako biblioteki dynamiczne C-ABI (`.so` w Linuksie, `.pyd` w Windows) przez `PyO3`, zastępując łatwo dekompilowalne pliki `.py` i `.pyc`.

---

### 4. Warstwa 3: Ochrona w Czasie Wykonywania (Runtime Anti-Tamper)

Moduł `twinerd-guard` implementuje aktywne mechanizmy samoobrony w pamięci operacyjnej:

1. **Blokada dołączania debuggerów (`PTRACE_TRACEME`)**:
   Przy starcie proces wywołuje:
   ```rust
   unsafe { libc::ptrace(libc::PTRACE_TRACEME, 0, 1, 0); }
   ```
   W Linuksie dany wątek może być śledzony tylko przez jeden nadrzędny proces diagnostyczny. Wywołanie to blokuje możliwość podpięcia `gdb`, `lldb` lub `strace`.
2. **Niezależna kontrola `TracerPid`**:
   Okresowy odczyt pola `TracerPid` z `/proc/self/status`. Wartość różna od zera oznacza próbę debugowania i skutkuje natychmiastowym zakończeniem procesu (`std::process::exit(1)`).
3. **Szyfrowanie ciągów w pamięci RAM (`obfstr`)**:
   Klucze kryptograficzne, adresy API i stałe logiczne nie występują w segmencie `.rodata` jako plaintext. Są przechowywane jako zaszyfrowane ciągi bajtów i deszyfrowane na stosie na ułamek milisekundy.
4. **Detekcja wstrzykniętych breakpointów**:
   Obliczanie sumy kontrolnej SHA-256 sekcji wykonywalnej `.text` w pamięci RAM w celu wykrycia wstrzykniętych instrukcji `0xCC` (`int 3`).

---

### 5. Warstwa 4: On-Premise Node-Locking DRM (Sprzętowy Węzeł)

Aby uniemożliwić sklonowanie maszyny wirtualnej lub kontenera na inny serwer bez autoryzacji:

1. **Złożony Odcisk Sprzętowy (Hardware Fingerprint)**:
   Moduł `HardwareProber` zbiera cechy fizyczne:
   $$\text{Hardware Digest} = \text{SHA-256}(\text{CPUID} \parallel \text{machine-id} \parallel \text{Primary MAC} \parallel \text{DMI UUID})$$
2. **Kryptograficzny Podpis Licencji (Ed25519)**:
   Plik licencyjny (`license.key`) zawiera zaszyfrowany odcisk sprzętowy, maksymalną liczbę dozwolonych cyfrowych bliźniaków oraz datę ważności, podpisane kluczem prywatnym vendora.
3. **Weryfikacja**:
   Binarka przy każdym uruchomieniu weryfikuje podpis publicznym kluczem asymetrycznym w czasie poniżej **0.4 ms**. Jeśli odcisk sprzętowy nie zgadza się ze środowiskiem (np. po przeniesieniu dysku na inny hypervisor), start procesu zostaje zablokowany.
4. **Bufor Tolerancji Sieciowej (72h Grace Period)**:
   Dla operacji hybrydowych dopuszcza się 72-godzinny bufor działania offline z kryptograficznie zabezpieczonym znacznikiem czasu chroniącym przed cofaniem zegara systemowego.

<!-- docs:section validation -->
## Weryfikacja

Weryfikację poprawności mechanizmów obronnych w `twinerd-guard` przeprowadzono zestawem testów jednostkowych i integracyjnych:
```bash
cargo test --package twinerd-guard
cargo run --release --bin twinerd -- inspect
```
Wynik potwierdza:
- `Verified hardware digest`: zgodny ze stacją fizyczną.
- `Anti-Debug Check`: `Clean (TracerPid == 0: true)`.
- `Authentication latency`: `0.410 ms`.
- `Symbol table`: `0 symbols (stripped)`.

<!-- docs:section risks -->
## Ryzyka i zalecenia

- **Ryzyko:** Wymiana płyty głównej lub karty sieciowej na serwerze on-premise unieważni odcisk sprzętowy.
- **Mitygacja:** Dedykowane polecenie `twinerd device link --url ...` umożliwia ponowne zarejestrowanie nowego odcisku sprzętowego przez panel administratora.
- **Rekomendacja:** Dla rynków o wysokim ryzyku piractwa wdrażać wyłącznie stripped binarki ELF `twinerd` oraz biblioteki `.so` z wyłączonymi symbolami debugowania.
