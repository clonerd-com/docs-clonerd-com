---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "admin-invite-code",
  "kind": "feature",
  "version": 1,
  "title": "Kod Zaproszenia od Administratora (CLONERD_INVITE_CODE)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-27",
  "source_revision": "247c55205685167ba6dadbef6253f0cdb9f683a2",
  "priority": "P2",
  "evidence": [
    "repo://src/auth.py",
    "repo://tests/test_auth.py"
  ]
}
---

# Kod Zaproszenia od Administratora (CLONERD_INVITE_CODE)

<!-- docs:section summary -->
## Cel i rezultat

Wdrożenie mechanizmu brzegowej ochrony rejestracji za pomocą jednorazowych lub rotacyjnych kodów zaproszeń administratora (`CLONERD_INVITE_CODE`). Zabezpiecza platformę przed botami i niekontrolowaną konsumpcją tokenów LLM.

<!-- docs:section details -->
## Zakres i rozwiązanie

1. **Wymóg Podania Kodu:**
   - Formularz rejestracji na `user.clonerd.com` weryfikuje pole `invite_code`.
   - Poprawne kody są weryfikowane kryptograficznie z solą w bazie danych tożsamości.
2. **Kody Błędów:**
   - W przypadku podania nieprawidłowego lub wygasłego kodu zwracany jest błąd `ERR_INVITE_CODE_INVALID` (HTTP 403).
3. **Zarządzanie Kodami:**
   - Panel `admin.clonerd.com` umożliwia generowanie puli kodów z limitem użyć i terminem ważności.

<!-- docs:section validation -->
## Weryfikacja

Weryfikacja testami automatycznymi modułu uwierzytelniania:
```bash
pytest app/tests/test_auth.py -k "test_invite_code_validation"
```

<!-- docs:section risks -->
## Ryzyka i mitygacja

- **Ryzyko:** Wyciek kodu publicznego umożliwiający rejestrację nieuprawnionym podmiotom.
- **Mitygacja:** Możliwość natychmiastowego unieważnienia kodu jednym kliknięciem w panelu administracyjnym.
