---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "device_activation_feature",
  "kind": "feature",
  "version": 2,
  "title": "Aktywacja i Parowanie Urządzeń (RFC 8628 Device Authorization & Pairing)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-26",
  "source_revision": "b633d55e8105cf67f63f538e1a3cae026bb4a055",
  "priority": "P2",
  "evidence": ["app/server/identity.py", "app/web/core/platform.js", "clonerd/src/clonerd/client.py", "tests/e2e/device_pairing.testql.toon.yaml"]
}
---

# Aktywacja i Parowanie Urządzeń (RFC 8628 Device Authorization & Pairing)

<!-- docs:section summary -->
## Cel i rezultat

Opis architektury i procedury bezpiecznego parowania rozproszonych urządzeń (laptopy deweloperskie, stacje robocze, serwery brzegowe) z centralną tożsamością Clonerd w oparciu o standard **RFC 8628 (OAuth 2.0 Device Authorization Grant)** z asymetrycznym podpisem kryptograficznym **Ed25519** i wyzwaniem PKCE SHA-256. 

System eliminuje przesyłanie haseł głównych i kluczy prywatnych przez sieć, obsługuje dwa silniki wykonawcze (**twinerd** w Rust oraz **clonerd** w Pythonie), gwarantuje tolerancyjną normalizację kodów wprowadzanych przez użytkownika (`[A-Za-z0-9]{4}-?[A-Za-z0-9]{4}`), automatyczne przejście do rejestru maszyn po zatwierdzeniu, a także weryfikację E2E za pomocą scenariuszy **TestQL**.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Przebieg Protokołu RFC 8628 Device Authorization

```mermaid
sequenceDiagram
    autonumber
    participant CLI as Silnik CLI (twinerd / clonerd)
    participant Cloud as Centralny Hub / API (:8891)
    participant UI as Konsola Web (app.clonerd.com.local)

    CLI->>CLI: Generowanie pary kluczy Ed25519 & PKCE verifier/challenge
    CLI->>Cloud: POST /api/identity/device {label, platform, public_key, code_challenge}
    Cloud-->>CLI: {device_code, user_code: "ABCD-EFGH", verification_uri, interval: 5}
    CLI->>CLI: Wyświetlenie kodu użytkownikowi i start pętli polling
    
    UI->>UI: Zalogowanie użytkownika do konsoli chmurowej
    UI->>Cloud: GET /api/identity/grants/{user_code} (normalizacja wielkości i myślnika)
    Cloud-->>UI: {user_code, label, platform, fingerprint}
    UI->>UI: Prezentacja karty weryfikacji tożsamości urządzenia
    UI->>Cloud: POST /api/identity/approve {code, confirm: true}
    Cloud->>Cloud: Przypisanie urządzenia do user_id, usunięcie ew. starych rewokacji
    Cloud-->>UI: {approved: true, device_id}
    UI->>UI: Automatyczna nawigacja do widoku Urządzeń (view=devices&tab=cards)

    loop Co interval sekund (np. 5s)
        CLI->>Cloud: POST /api/identity/poll {device_code, code_verifier, proof: JWT(EdDSA)}
    end
    Cloud-->>CLI: {access_token, refresh_token, offline_lease, device_id}
    CLI->>CLI: Zapis do ~/.clonerd/device.json / odblokowanie runtime
```

### 2. Silniki CLI i Polecenia Uruchomieniowe

Użytkownik ma do wyboru dwa kompatybilne silniki maszynowe:

1. **Twinerd (Rust Native Core)** — silnik skompilowany do pojedynczego binaru ELF bez zewnętrznych zależności:
   ```bash
   twinerd device link --url https://app.clonerd.com.local
   ```
2. **Clonerd (Standard Python/Docker Engine)** — silnik kontenerowy ze wsparciem środowisk deweloperskich:
   ```bash
   clonerd device link --url https://app.clonerd.com.local --insecure --reset
   ```
   *Flagi specjalne w `clonerd`:*
   - `--reset` / `--force`: Usuwa stary plik `device.json`, generując świeżą tożsamość i unikając konfliktów własności `409 Conflict`.
   - `--insecure` (`-k`): Akceptuje lokalny certyfikat Caddy TLS w środowisku `.local`.
   - `--ca-cert` / `--cacert`: Wskazuje ścieżkę do certyfikatu głównego urzędu certyfikacji (Root CA).

### 3. Normalizacja Kodu Urządzenia i Zachowanie UI

W celu wyeliminowania błędów użytkownika (`422 Unprocessable Entity` lub odrzucenia przez formularz przeglądarki):
- **Wzorzec wejściowy:** Akceptuje format z myślnikiem lub bez niego oraz dowolną wielkość liter (`[A-Za-z0-9]{4}-?[A-Za-z0-9]{4}`).
- **Backend Pydantic & Logika:** Klasy `ApproveDevice` i `PairApprove` akceptują znaki elastycznie, a funkcja `_normalize_code` w `server/identity.py` dokonuje automatycznego uppercase i wstrzyknięcia separatora:
  ```python
  def _normalize_code(self, code):
      code = (code or '').strip().upper()
      if len(code) == 8 and '-' not in code:
          code = code[:4] + '-' + code[4:]
      return code
  ```
- **Interakcja UI (`web/core/platform.js`):** Po pomyślnym zatwierdzeniu aktywacji (`platform-approve`), interfejs wywołuje `show('devices')` oraz `platformRefresh()`, co natychmiast przenosi użytkownika do listy aktywnych maszyn z widocznym nowym urządzeniem.

### 4. Ponowne Dołączanie (Re-claim) i Bezpieczeństwo

- **Rozwiązanie konfliktu 409:** Wcześniej odwołane urządzenie (`revoked == 1`) może zostać ponownie przypisane do nowego konta lub po reinstalacji bez blokady `409 Conflict`.
- **Jawna odmowa (`denied=1`):** W przypadku faktycznego konfliktu własności (próba przejęcia aktywnego urządzenia innego użytkownika), system zapisuje stan `denied=1` w tabeli `device_grants`, dzięki czemu klient CLI natychmiast dowiaduje się o odrzuceniu autoryzacji zamiast czekać 10 minut na wygaśnięcie grantu.
- **Odwołanie (Revocation):** Kliknięcie „Odłącz urządzenie” wykonuje `POST /api/identity/devices/{device_id}/revoke`, unieważniając tokeny odświeżające w tabeli `identity_refresh`.

<!-- docs:section validation -->
## Weryfikacja

Weryfikacja procesu odbywa się wielowarstwowo:

1. **Scenariusz E2E TestQL (API & Protokół RFC 8628):**
   ```bash
   testql run tests/e2e/device_pairing.testql.toon.yaml
   ```
   *Zakres: 34 asercje weryfikujące `healthz`, `login` z sesją cookiejar i tokenem CSRF, utworzenie grantu, odpytanie, zatwierdzenie, odczyt listy urządzeń oraz odwołanie.*

2. **Automatyczny Test Przeglądarkowy (Playwright / Headless Chrome):**
   Weryfikacja przejścia przez formularz Web UI z wpisaniem małych liter bez myślnika (`hxqnwmub`), zaznaczeniem zgody i potwierdzeniem auto-nawigacji do widoku kart urządzeń.

3. **Testy jednostkowe platformy backendowej:**
   ```bash
   pytest app/tests/test_platform.py -k "test_device_grant_code_normalization"
   ```

4. **Testy CLI clonerd:**
   ```bash
   pytest clonerd/tests/test_cli_unified.py
   ```

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Przechwycenie kodu wyświetlanego w terminalu przez osoby trzecie w sieci lokalnej przed zatwierdzeniem przez właściciela.
- **Mitygacja:** Kod wygasa bezpowrotnie po 600 sekundach; zatwierdzenie wymaga jawnego potwierdzenia odcisku palca klucza publicznego (SHA-256 fingerprint) w przeglądarce zalogowanego użytkownika.
- **Następny krok:** Dodanie natywnego podpisu sprzętowego z bezpiecznej enklawy TPM 2.0 / Apple Secure Enclave w silniku `twinerd`.
