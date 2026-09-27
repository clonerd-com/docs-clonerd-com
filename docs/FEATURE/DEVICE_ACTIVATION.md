---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "device-activation",
  "kind": "feature",
  "version": 1,
  "title": "Aktywacja i Parowanie Urządzeń (RFC 8628 Device Authorization)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-27",
  "source_revision": "247c55205685167ba6dadbef6253f0cdb9f683a2",
  "priority": "P2",
  "evidence": [
    "repo://app/server/identity.py",
    "repo://clonerd/src/clonerd/client.py"
  ]
}
---

# Aktywacja i Parowanie Urządzeń (RFC 8628 Device Authorization)

<!-- docs:section summary -->
## Cel i rezultat

Opis architektury i procedury bezpiecznego parowania rozproszonych stacji roboczych z centralną tożsamością Clonerd w oparciu o standard RFC 8628 (Device Authorization Flow) z podpisem kryptograficznym Ed25519.

<!-- docs:section details -->
## Zakres i rozwiązanie

1. **Przebieg Parowania Urządzenia:**
   - CLI generuje parę kluczy Ed25519 i wysyła `POST /api/identity/device` z odciskiem klucza publicznego.
   - Serwer zwraca `user_code` (8 znaków, np. `ABCD-EFGH`) oraz `verification_uri`.
   - Użytkownik wprowadza kod w przeglądarce i zatwierdza połączenie urządzenia.
   - CLI odpytuje cyklicznie endpoint `POST /api/identity/poll` do momentu uzyskania tokenu sesyjnego.
2. **Normalizacja Kodów:**
   - Obsługa wprowadzania małych/wielkich liter z myślnikiem lub bez niego (`[A-Za-z0-9]{4}-?[A-Za-z0-9]{4}`).
3. **Zarządzanie i Odwoływanie:**
   - Panel urządzeń umożliwia natychmiastowe odwołanie tokenów (`POST /api/identity/devices/{id}/revoke`).

<!-- docs:section validation -->
## Weryfikacja

Weryfikacja protokołu i normalizacji kodów:
```bash
pytest app/tests/test_platform.py -k "test_device_grant_code_normalization"
```

<!-- docs:section risks -->
## Ryzyka i mitygacja

- **Ryzyko:** Przechwycenie kodu wyświetlanego w terminalu przez osobę trzecią.
- **Mitygacja:** Kod wygasa automatycznie po 600 sekundach, a zatwierdzenie wymaga potwierdzenia odcisku palca klucza w przeglądarce zalogowanego użytkownika.
