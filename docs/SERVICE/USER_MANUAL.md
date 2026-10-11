---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "user-manual",
  "kind": "service",
  "version": 4,
  "title": "Podręcznik operatora clonerd-com/docs-clonerd-com",
  "status": "proposed",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-10-07",
  "source_revision": "cff17ae00d9f67527176eaa125b6dfb2dd9cd412",
  "priority": "P2",
  "evidence": [
    "repo://clonerd-com/docs-clonerd-com/VERSION",
    "repo://clonerd-com/docs-clonerd-com/scripts/backup.py",
    "repo://clonerd-com/docs-clonerd-com/scripts/build-sw.py",
    "repo://clonerd-com/docs-clonerd-com/docs/compiler/i18n.py",
    "repo://clonerd-com/docs-clonerd-com/README.md"
  ]
}
---

# Podręcznik operatora clonerd-com/docs-clonerd-com

<!-- docs:section summary -->
## Cel i rezultat

Udostępnia operatorowi źródła konfiguracji i odróżnia udokumentowany interfejs od nieweryfikowanych możliwości.

<!-- docs:section details -->
## Zakres i rozwiązanie

Repozytorium `clonerd-com/docs-clonerd-com`, obserwowana wersja `0.1.0`, baza `cff17ae00d9f67527176eaa125b6dfb2dd9cd412`. Źródła: [VERSION](../../VERSION), [scripts/backup.py](../../scripts/backup.py), [scripts/build-sw.py](../../scripts/build-sw.py), [docs/compiler/i18n.py](../../docs/compiler/i18n.py).

Model roboczy: [usermanual-observation.json](../standards/usermanual-observation.json). Zawiera 0 odczytów zmiennych środowiska, 0 literalnych tras GET i 0 literalnych tras mutacji z ograniczonej próbki kodu Python.

Przeczytaj README i źródła przed uruchomieniem. Prefiksy routerów, autoryzacja, wymagane wartości konfiguracji i idempotencja potrzebują przeglądu. Nie ustalono DSL, mapy UI ani aktywnego cyfrowego bliźniaka; puste tablice oznaczają brak dowodu w próbce.

## Udokumentowana obsługa

To portal dokumentacyjny. Indeks [docs/README.md](../README.md) wskazuje przewodniki i runbooki. README umieszcza statyczny portal w public/ i opisuje Caddy jako serwer; sam opis nie potwierdza działającej domeny. Udokumentowana kontrola lokalna: `wellman check --root .` i `./project/governance-check.sh`.

Źródło: [README](../../README.md) w podanej bazie. Powyższe instrukcje sprawdzono w źródle; nie wykonano opisanych uruchomień ani zmian usług.

## Deklaracje wejść CLI

W manifestach pyproject.toml, package.json i Cargo.toml nie ustalono jawnych deklaracji wejść CLI. Nie dowodzi to braku interfejsu w projekcie; instrukcje README powyżej mają osobne źródło.

Deklaracje potwierdzono w obiektach Git, bez uruchamiania poleceń. Dostępność programu, argumenty i efekty wymagają osobnej kontroli; nie kopiowano treści skryptów npm ani poświadczeń.

## Znalezienie instrukcji diagnostycznej

1. W [indeksie dokumentacji](../README.md) wybierz komponent odpowiadający za zgłoszenie.
2. Dla zaproszeń administratora otwórz [ADMIN_INVITE_CODE](../FEATURE/ADMIN_INVITE_CODE.md); dla resetu środowiska demonstracyjnego [DEMO_MODE_DATABASE](../FEATURE/DEMO_MODE_DATABASE.md).
3. Dla problemu z wyborem hosta lub domeny sprawdź [URL_AND_DOMAIN_ROUTING](../ARCHITECTURE/URL_AND_DOMAIN_ROUTING.md) przed zmianą konfiguracji usługi.
4. Sprawdź lokalną dokumentację poleceniem `bash project/governance-check.sh` w katalogu głównym repozytorium. Wynik kontroli dokumentacji nie potwierdza dostępności portalu produkcyjnego.

Powyższe ścieżki są lokalnymi dokumentami wersjonowanymi w tej dostawie. Publikacja źródeł przez PR pozostawia wdrożenie portalu osobnym etapem.

<!-- docs:section validation -->
## Weryfikacja

Model przechodzi schemat wellmanifest.usermanual/v1. Zbadano najwyżej osiem modułów Python; pozostałe języki i działające API nie były testowane. Pełny podręcznik wymaga analizy wszystkich publicznych interfejsów oraz testu driftu CQRS.

<!-- docs:section risks -->
## Ryzyka i następny krok

To podręcznik roboczy, a nie potwierdzenie gotowości produkcyjnej. Po weryfikacji modelu przygotuj normatywną publikację doc/USER_MANUAL.md i doc/usermanual.json w osobnym przyjętym zakresie. Nie ponawiaj mutacji bez dowodu idempotencji.
