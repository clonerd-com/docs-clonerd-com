---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "multidomain-e2e-verification",
  "kind": "service",
  "version": 1,
  "title": "Procedura Weryfikacji E2E Subdomen Ekosystemu Clonerd",
  "status": "implemented",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-27",
  "source_revision": "247c55205685167ba6dadbef6253f0cdb9f683a2",
  "priority": "P2",
  "evidence": [
    "repo://scripts/check-multidomain-e2e.py"
  ]
}
---

# Procedura Weryfikacji E2E Subdomen Ekosystemu Clonerd

<!-- docs:section summary -->
## Cel i rezultat

Wdrożenie zautomatyzowanej procedury testowej `check-multidomain-e2e.py` do weryfikacji zdrowia, poprawności renderowania DOM oraz integralności nawigacji na wszystkich 10 publicznych subdomenach produkcyjnych.

<!-- docs:section details -->
## Zakres i rozwiązanie

1. **Zakres Badania:**
   - Pobranie i analiza każdej z 10 subdomen (`clonerd.com`, `app`, `user`, `api`, `docs`, `status`, `admin`, `pay`, `get`, `sh`).
   - Weryfikacja kodów odpowiedzi HTTP (wymagane 200 OK).
   - Potwierdzenie obecności i załadowania Web Componentu `<clonerd-nav>`.
   - Sprawdzenie metryk DOM: `scrollWidth <= clientWidth` (brak poziomego paska przewijania).
2. **Raportowanie:**
   - Wyświetlenie podsumowania tabelarycznego w terminalu oraz zapis szczegółowego raportu JSON.

<!-- docs:section validation -->
## Weryfikacja

Wykonanie testu w środowisku produkcyjnym:
```bash
python3 scripts/check-multidomain-e2e.py
```
Raportuje `ALL 10 SUBDOMAINS PASSED (10/10)`.

<!-- docs:section risks -->
## Ryzyka i mitygacja

- **Ryzyko:** Fałszywe alarmy spowodowane chwilowymi problemami sieciowymi resolwera DNS.
- **Mitygacja:** Automatyczne ponawianie zapytań (do 3 prób) z backoffem czasowym.
