---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "demo_mode_database_feature",
  "kind": "feature",
  "version": 1,
  "title": "Tryb Demonstracyjny i Automatyczny Reset Bazy Sandbox (demo.sqlite3)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-25",
  "source_revision": "eb8b52b5f3d80c2581870c307f30ad0751c49bc4",
  "priority": "P2",
  "evidence": ["src/demo.py", "tests/test_demo.py"]
}
---

# Tryb Demonstracyjny i Automatyczny Reset Bazy Sandbox (demo.sqlite3)

<!-- docs:section summary -->
## Cel i rezultat

Wdrożenie dedykowanego trybu demonstracyjnego (`mode=demo`), pozwalającego ewaluatorom, recenzentom i nowym użytkownikom na swobodną interakcję z w pełni wypełnionym środowiskiem (przykładowe konta, cyfrowe bliźniaki, dostawcy AI, aktywne przestrzenie) bez ryzyka naruszenia rzeczywistych danych użytkowników produkcyjnych.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Gwarancje Trybu Demo

1. **Zero Kontaminacji**: Wszystkie operacje zapisu i odczytu w trybie demo są kierowane do odizolowanej bazy danych `demo.sqlite3`. Główna baza danych (`clonerd.sqlite3` lub produkcyjny PostgreSQL) pozostaje całkowicie nienaruszona.
2. **Deterministyczny Reset przy Wejściu**: Każdorazowe przełączenie na tryb demo (przez selektor `mode.set=demo` lub parametr URL `?mode=demo`) automatycznie odtwarza bazę `demo.sqlite3` z czystego szablonu `demo-template.sqlite3`.
3. **Swoboda Eksploracji**: Użytkownik może edytować, usuwać i tworzyć zasoby w sesji demo. Po powrocie do trybu `user` lub `auto`, jego prawdziwe konto pozostaje w nienaruszonym stanie.

### 2. Architektura Przepływu

```mermaid
flowchart TD
    Client["Klient UI (app / user)\nPrzełącznik trybów"]
    Client -->|mode=demo| AppDemo["Aplikacja Clonerd (tryb demo)"]
    Client -->|mode=user| AppProd["Aplikacja Clonerd (tryb user)"]
    
    AppDemo -->|Automatyczny klon przy wejściu| Sandbox[("demo.sqlite3 (Sandbox)")]
    Template[("demo-template.sqlite3")] --> Sandbox
    
    AppProd --> LiveDB[("clonerd.sqlite3 / PostgreSQL")]
```

<!-- docs:section validation -->
## Weryfikacja

1. Test przełączenia na tryb demo i resetu:
   ```bash
   curl -s "http://127.0.0.1:8787/api/mode?set=demo" | jq .status
   ```
2. Potwierdzenie braku modyfikacji w bazie głównej:
   - Weryfikacja niezmienności sumy SHA-256 pliku głównej bazy danych po operacjach zapisu w sesji demo.

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Pozostawienie niezwolnionych blokad SQLite przy szybkim przełączaniu trybów.
- **Mitygacja:** Użycie trybu WAL (Write-Ahead Logging) oraz krótkich limitów `busy_timeout`.
- **Następny krok:** Automatyczne odświeżanie danych demonstracyjnych z zachowaniem spójności czasowej.
