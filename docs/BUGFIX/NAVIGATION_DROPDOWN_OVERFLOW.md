---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "navigation-dropdown-overflow",
  "kind": "bugfix",
  "version": 1,
  "title": "Rozwiązanie Błędu Przepełnienia Menu Nawigacyjnego clonerd-nav",
  "status": "implemented",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-27",
  "source_revision": "247c55205685167ba6dadbef6253f0cdb9f683a2",
  "priority": "P1",
  "evidence": [
    "repo://public/clonerd-nav.js",
    "repo://scripts/check-multidomain-e2e.py"
  ]
}
---

# Rozwiązanie Błędu Przepełnienia Menu Nawigacyjnego clonerd-nav

<!-- docs:section summary -->
## Cel i rezultat

Eliminacja błędu renderowania menu nawigacyjnego `<clonerd-nav>`, w którym lista usług i kafelki aplikacji powodowały horyzontalny pasek przewijania (overflow) na urządzeniach mobilnych oraz w panelach statusu `status.clonerd.com`.

<!-- docs:section details -->
## Zakres i rozwiązanie

1. **Przyczyna Błędu:**
   - Sztywna szerokość kontenera menu (560px) bez uwzględnienia szerokości viewportu (`100vw`).
   - Długie etykiety tekstowe rozpychające kolumny CSS grid przy braku `min-width: 0`.
2. **Zastosowane Poprawki:**
   - Zastosowanie dynamicznej szerokości kontenera: `width: min(560px, calc(100vw - 32px))` z `overflow: hidden`.
   - Wymuszenie ścisłych torów siatki: `grid-template-columns: repeat(2, minmax(0, 1fr))` z `min-width: 0` na elementach potomnych.
   - Dodanie obcinania tekstu z wielokropkiem: `overflow: hidden; text-overflow: ellipsis; white-space: nowrap`.
   - Propagacja poprawionego komponentu do wszystkich 8 subdomen publicznych.

<!-- docs:section validation -->
## Weryfikacja

Weryfikacja automatyczna Playwright/Chromium na wszystkich 10 subdomenach:
```bash
python3 scripts/check-multidomain-e2e.py
```
Wynik: 10/10 subdomen zaliczonych pomyślnie z brakiem overflow horyzontalnego.

<!-- docs:section risks -->
## Ryzyka i mitygacja

- **Ryzyko:** Zmiana wyglądu menu na niestandardowych rozdzielczościach ekranu.
- **Mitygacja:** Hermetyzacja stylów w Shadow DOM Web Componentu oraz weryfikacja wizualna na snapshotach desktop i mobile.
