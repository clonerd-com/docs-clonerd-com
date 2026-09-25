---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "admin_invite_code_feature",
  "kind": "feature",
  "version": 1,
  "title": "Kod Zaproszenia od Administratora (CLONERD_INVITE_CODE)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-25",
  "source_revision": "eb8b52b5f3d80c2581870c307f30ad0751c49bc4",
  "priority": "P2",
  "evidence": ["src/auth.py", "tests/test_auth.py"]
}
---

# Kod Zaproszenia od Administratora (CLONERD_INVITE_CODE)

<!-- docs:section summary -->
## Cel i rezultat

Wymóg podania ważnego Kodu Zaproszenia od Administratora (`CLONERD_INVITE_CODE`) podczas rejestracji nowych użytkowników na instancjach wielodostępnych i chmurowych. Mechanizm zabezpiecza środowisko przed masową, niekontrolowaną rejestracją, chroni budżety tokenów AI i pozwala operatorom na selektywne dopuszczanie użytkowników do platformy.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Cele Bezpieczeństwa

1. **Blokada Otwartej Rejestracji Publicznej**: Zapobieganie tworzeniu anonimowych kont nadużywających zasobów obliczeniowych i zewnętrznych providerów LLM.
2. **Kontrola Dostępu i Alokacji Zasobów**: Kody wydawane są wyłącznie uprawnionym członkom zespołów lub użytkownikom pilotażowym.
3. **Zróżnicowanie Środowisk**:
   - **Lokalnie / Dev (`CLONERD_ROLE=local`)**: Walidacja kodu może być pomijana lub uzupełniana domyślnym kodem deweloperskim.
   - **Produkcja (`CLONERD_ROLE=cloud`)**: Serwer ściśle wymusza zgodność `CLONERD_INVITE_CODE`. Próby rejestracji bez poprawnego kodu kończą się błędem `ERR_INVITE_CODE_INVALID` (HTTP 403).

### 2. Przebieg Rejestracji

1. Formularz rejestracji na `app.clonerd.com` i `user.clonerd.com` wymaga pól:
   - Adres e-mail,
   - Hasło,
   - **Kod zaproszenia od administratora** (`invite_code`).
2. Backend weryfikuje hash przesłanego kodu z wartością w zmiennej środowiskowej.
3. Po pomyślnej weryfikacji tworzone jest konto użytkownika oraz domyślna granica tenanta.

### 3. Konfiguracja dla Administratorów

W pliku `.env` wdrożenia:
```bash
CLONERD_INVITE_CODE="example-secure-admin-invitation-code"
```

Rotacja kodu nie unieważnia istniejących kont — dotyczy wyłącznie nowych rejestracji.

<!-- docs:section validation -->
## Weryfikacja

1. Próba rejestracji bez kodu:
   - Oczekiwana odpowiedź HTTP 403 z kodem błędu `ERR_INVITE_CODE_INVALID`.
2. Rejestracja z poprawnym kodem:
   - Pomyślne utworzenie konta i sesji JWT.

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Przechwycenie kodu zaproszenia przez osoby nieuprawnione.
- **Mitygacja:** Możliwość natychmiastowej rotacji kodu w `.env` i przeładowania konfiguracji bez restartu bazy.
- **Następny krok:** Wdrożenie jednorazowych kodów zaproszeń przypisanych do konkretnego adresu e-mail.
