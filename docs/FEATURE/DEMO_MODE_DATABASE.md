---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "demo-mode-database",
  "kind": "feature",
  "version": 1,
  "title": "Tryb Demonstracyjny i Automatyczny Reset Bazy Sandbox (demo.sqlite3)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-27",
  "source_revision": "247c55205685167ba6dadbef6253f0cdb9f683a2",
  "priority": "P3",
  "evidence": [
    "repo://src/demo.py",
    "repo://tests/test_demo.py"
  ]
}
---

# Tryb Demonstracyjny i Automatyczny Reset Bazy Sandbox (demo.sqlite3)

<!-- docs:section summary -->
## Cel i rezultat

Wdrożenie izolowanego środowiska demonstracyjnego pozwalającego użytkownikom testować pełną funkcjonalność aplikacji i cyfrowych bliźniaków bez konieczności podawania karty kredytowej ani ryzyka zanieczyszczenia bazy produkcyjnej.

<!-- docs:section details -->
## Zakres i rozwiązanie

1. **Izolacja Bazy Danych:**
   - Sesje demonstracyjne korzystają z tymczasowej bazy `demo.sqlite3` tworzonej z czystego szablonu `demo-template.sqlite3`.
2. **Cykliczny Reset:**
   - Baza demonstracyjna jest automatycznie przywracana do stanu początkowego po wygaśnięciu sesji lub co 60 minut.
3. **Ochrona Transakcji Płatniczych:**
   - Wszelkie transakcje fakturowe w trybie demo posiadają znacznik `is_demo=true` i nie generują wpisów księgowych KSeF.

<!-- docs:section validation -->
## Weryfikacja

Weryfikacja procesu resetu i izolacji danych:
```bash
pytest app/tests/test_demo.py -k "test_demo_db_reset"
```

<!-- docs:section risks -->
## Ryzyka i mitygacja

- **Ryzyko:** Przeniknięcie danych sesji demonstracyjnej do tabel produkcyjnych.
- **Mitygacja:** Separacja połączeń na poziomie puli SQLite; połączenia demo wskazują wyłącznie na wydzielony plik w `/tmp/clonerd-demo/`.
