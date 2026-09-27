---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "admin-entitlements-and-paywall",
  "kind": "feature",
  "version": 1,
  "title": "Bramka Uprawnień Administracyjnych i Paywall (Plan Teams)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-27",
  "source_revision": "247c55205685167ba6dadbef6253f0cdb9f683a2",
  "priority": "P2",
  "evidence": [
    "repo://docs/dsl/entitlements-access.dsl.json",
    "repo://tests/test_entitlements.py"
  ]
}
---

# Bramka Uprawnień Administracyjnych i Paywall (Plan Teams)

<!-- docs:section summary -->
## Cel i rezultat

Opis reguł biznesowych i endpointów API bramkowania dostępu do panelu administracyjnego (`admin.clonerd.com`). Zapewnia ochronę funkcji zarządzania zespołami, transparentny paywall oraz izolację operacji komercyjnych.

<!-- docs:section details -->
## Zakres i rozwiązanie

1. **Reguła Dostępu do `admin.clonerd.com`:**
   - Dostęp wymaga aktywnej subskrypcji Teams lub uprawnień administratora platformy (`is_platform_admin=true`).
   - Użytkownicy planu bezpłatnego (Solo) napotykają Paywall przekierowujący do zakupu (`https://pay.clonerd.com/checkout?plan=teams`).
2. **Kontrakt API `check_admin_entitlements`:**
   - Zwraca stan uprawnień: `can_access_admin: boolean`, listę zarządzanych zespołów `managed_teams` oraz adres paywalla `paywall_url`.
3. **Kody Błędów:**
   - `HTTP 402 Payment Required` przy próbie tworzenia zespołów bez subskrypcji.
   - `HTTP 403 Forbidden` przy braku uprawnień administracyjnych w zespole.

<!-- docs:section validation -->
## Weryfikacja

Weryfikacja reguł w oparciu o specyfikację DSL i testy jednostkowe:
```bash
python3 -c "import json; dsl=json.load(open('docs/dsl/entitlements-access.dsl.json')); print('OK')"
pytest tests/test_entitlements.py
```

<!-- docs:section risks -->
## Ryzyka i mitygacja

- **Ryzyko:** Próba ominięcia bramki przez manipulację nagłówkami autoryzacyjnymi po stronie klienta.
- **Mitygacja:** Weryfikacja uprawnień odbywa się po stronie serwera w warstwie middleware przy każdym wywołaniu API.
