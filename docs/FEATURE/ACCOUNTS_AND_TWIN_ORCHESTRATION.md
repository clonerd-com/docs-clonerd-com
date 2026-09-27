---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "accounts-and-twin-orchestration",
  "kind": "feature",
  "version": 1,
  "title": "Orkiestracja Silników Twinerd i Clonerd z Pakietem clonerd-accounts",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-27",
  "source_revision": "247c55205685167ba6dadbef6253f0cdb9f683a2",
  "priority": "P1",
  "evidence": [
    "repo://docs/FEATURE/TWINERD_RUST_CORE.md"
  ]
}
---

# Orkiestracja Silników Twinerd i Clonerd z Pakietem clonerd-accounts

<!-- docs:section summary -->
## Cel i rezultat

Przewodnik architektoniczny po orkiestracji silników klonowania stacji roboczych (Rust Twinerd vs Python Clonerd) oraz integracji z niezależnym pakietem zarządzania tożsamością i poświadczeniami `clonerd-accounts`.

<!-- docs:section details -->
## Zakres i rozwiązanie

1. **Wyodrębnienie Pakietu `clonerd-accounts`:**
   - Samodzielna biblioteka i narzędzie CLI odpowiedzialne za bezpieczne skanowanie poświadczeń lokalnych (klucze API, konfiguracje SSH, profile chmurowe).
   - Bezpieczne wstrzykiwanie zmiennych środowiskowych do cyfrowych bliźniaków w odizolowanym kontenerze.
2. **Porównanie Silników Wykonawczych:**
   - **Twinerd (Rust):** subsekundowe tworzenie migawek CoW, natywne wirtualne wyświetlacze, sprzętowe kodowanie wideo GPU i stripped binarne ELF.
   - **Clonerd (Python):** stabilny silnik kontenerowy Docker zapewniający pełną kompatybilność ze starszą infrastrukturą.
3. **Unifikacja CLI:**
   - Wspólne polecenia parowania `twinerd device link` oraz `clonerd device link` obsługujące ten sam protokół tożsamości.

<!-- docs:section validation -->
## Weryfikacja

Weryfikacja działania integracji CLI i wstrzykiwania poświadczeń:
```bash
pytest clonerd/tests/test_cli_unified.py
```

<!-- docs:section risks -->
## Ryzyka i mitygacja

- **Ryzyko:** Niezamierzony wyciek wrażliwych kluczy z profilu lokalnego do publicznego snapshotu bliźniaka.
- **Mitygacja:** Czarna lista wzorców kluczy prywatnych i automatyczne maskowanie poświadczeń przed zapisem migawki.
