---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "admin_entitlements_and_paywall_feature",
  "kind": "feature",
  "version": 1,
  "title": "Bramka Uprawnień Administracyjnych i Paywall (Plan Teams)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-25",
  "source_revision": "eb8b52b5f3d80c2581870c307f30ad0751c49bc4",
  "priority": "P2",
  "evidence": ["docs/dsl/entitlements-access.dsl.json", "tests/test_entitlements.py"]
}
---

# Bramka Uprawnień Administracyjnych i Paywall (Plan Teams)

<!-- docs:section summary -->
## Cel i rezultat

Opis reguł biznesowych, endpointów API oraz zachowania interfejsu użytkownika w odniesieniu do bramkowania dostępu do panelu administracyjnego (`admin.clonerd.com`) w zależności od stanu płatności i subskrypcji. Zapewnia ochronę funkcji zarządzania zespołami, przejrzyste komunikaty paywalla oraz izolację faktur w trybie demo.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Reguła Biznesowa: Kto ma dostęp do `admin.clonerd.com`?

Domyślnie każdy użytkownik rejestrujący konto na `user.clonerd.com` otrzymuje dostęp do:
- **`user.clonerd.com`** (zarządzanie kontem i profilami)
- **`app.clonerd.com`** (indywidualne cyfrowe bliźniaki i zadania jednoosobowe)

Dostęp do **`admin.clonerd.com`** (oraz tworzenia i zarządzania zespołami) przysługuje **wyłącznie** w dwóch przypadkach:
1. **Wykupiony i aktywny plan Teams**: Użytkownik opłacił subskrypcję Teams przez `pay.clonerd.com` i jest założycielem / właścicielem (`role: owner`) lub wyznaczonym administratorem (`role: admin`) zespołu.
2. **Administrator Platformy**: Konto posiada flagę `is_platform_admin=true` lub należy do domeny operatorskiej `@clonerd.local`.

Użytkownicy w planie bezpłatnym (Solo/Free) próbujący wejść na `admin.clonerd.com` napotykają Paywall przekierowujący do zakupu planu Teams (`https://pay.clonerd.com/checkout?plan=teams`).

### 2. Kontrakt API: `Teams.check_admin_entitlements`

Logika bramkowania dostępu ewaluowana jest przez metodę `check_admin_entitlements(user)`:

#### Wynik dla użytkownika bez subskrypcji (Solo Free):
```json
{
  "user_id": "usr-solo-123",
  "email": "jan@example.com",
  "name": "Jan Kowalski",
  "is_platform_admin": false,
  "has_teams_plan": false,
  "can_access_admin": false,
  "personal_team_id": "550e8400-e29b-41d4-a716-446655440000",
  "teams": [],
  "managed_teams": [],
  "paywall_url": "https://pay.clonerd.com/checkout?plan=teams"
}
```

#### Wynik dla Założyciela / Właściciela Zespołu (Team Founder):
```json
{
  "user_id": "usr-founder-456",
  "email": "anna@startup.com",
  "name": "Anna Nowak",
  "is_platform_admin": false,
  "has_teams_plan": true,
  "can_access_admin": true,
  "personal_team_id": "6ba7b810-9dad-11d1-80b4-00c04fd430c8",
  "teams": [
    {
      "id": "team-startup-1",
      "name": "StartUp Labs",
      "role": "owner",
      "budget": 250.0
    }
  ],
  "managed_teams": [
    {
      "id": "team-startup-1",
      "name": "StartUp Labs",
      "role": "owner",
      "budget": 250.0
    }
  ],
  "paywall_url": null
}
```

### 3. Kody Błędów i Zachowanie Bramki Bezpieczeństwa

* **`HTTP 402 Payment Required`**: Zwracany przy próbie wywołania `POST /api/teams` (tworzenie zespołu) przez użytkownika bez aktywnej subskrypcji.
* **`HTTP 403 Forbidden`**: Zwracany przy próbie modyfikacji ustawień integracji lub zespołu przez użytkownika z rolą `member` (brak uprawnień administracyjnych).

### 4. Izolacja Płatności Demo

- Faktury wystawione w trybie demo posiadają znacznik `is_demo: true`.
- Endpoint subskrypcji `/v1/pay/subscription` klasyfikuje takie zdarzenia jako `state: demo` z planem `free`.
- Faktura demonstracyjna nigdy nie odblokowuje komercyjnego dostępu do `admin.clonerd.com`.

<!-- docs:section validation -->
## Weryfikacja

Reguły te są formalnie zdefiniowane w pliku [`docs/dsl/entitlements-access.dsl.json`](../dsl/entitlements-access.dsl.json) w sekcji `entitlement_policy.gating_matrix`.
1. Walidacja deklaracji DSL:
   ```bash
   python3 -c "import json; dsl=json.load(open('docs/dsl/entitlements-access.dsl.json')); print(len(dsl['entitlement_policy']['gating_matrix']))"
   ```
2. Testy jednostkowe bramki:
   ```bash
   pytest tests/test_entitlements.py
   ```

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Próba ominięcia bramki przez manipulację nagłówkami autoryzacyjnymi po stronie klienta.
- **Mitygacja:** Serwer weryfikuje uprawnienia w warstwie middleware przy każdym wywołaniu API, niezależnie od stanu UI.
- **Następny krok:** Obsługa zaproszeń do zespołu przez kody jednorazowe z przypisanym budżetem tokenów.
