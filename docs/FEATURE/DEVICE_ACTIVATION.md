---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "device_activation_feature",
  "kind": "feature",
  "version": 1,
  "title": "Aktywacja i Parowanie Urządzeń (Device Activation & Pairing)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-25",
  "source_revision": "eb8b52b5f3d80c2581870c307f30ad0751c49bc4",
  "priority": "P2",
  "evidence": ["src/identity.py", "tests/test_device_activation.py"]
}
---

# Aktywacja i Parowanie Urządzeń (Device Activation & Pairing)

<!-- docs:section summary -->
## Cel i rezultat

Opis protokołu bezpiecznego parowania rozproszonych urządzeń (laptopy deweloperskie, stacje robocze, serwery brzegowe) z centralną tożsamością Clonerd bez przesyłania przez sieć długożyjących haseł głównych ani kluczy prywatnych. System zapewnia obustronną autoryzację kryptograficzną, odkrywanie lokalnych narzędzi MCP/LLM oraz natychmiastowe unieważnianie dostępu.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Przebieg Parowania Urządzenia

```mermaid
sequenceDiagram
    autonumber
    participant Local as Urządzenie Lokalne (app.clonerd.local)
    participant User as Przeglądarka Użytkownika (app.clonerd.com)
    participant Central as Centralna Tożsamość (user.clonerd.com)

    Local->>Local: Generowanie pary kluczy i kodu (np. ABCD-EFGH)
    Local->>Local: Wystawienie oczekującego stanu parowania
    User->>Local: Odczyt kodu z ekranu/terminala
    User->>Central: Wprowadzenie kodu w "Aktywuj / Dodaj urządzenie"
    Central->>User: Zwrócenie podglądu (Nazwa, Platforma, Odcisk klucza)
    User->>Central: Potwierdzenie ("To moje urządzenie")
    Central->>Local: Wymiana podpisanej atestacji / wydanie grantu
    Local->>Local: Odblokowanie runtime i szyfrowana synchronizacja
```

### 2. Generowanie Kodu i Podgląd

1. Urządzenie lokalne generuje 8-znakowy, czytelny kod `XXXX-YYYY` (ważny przez 10–15 minut).
2. Użytkownik wprowadza kod w panelu **Konfiguracja / Urządzenia**.
3. Endpoint `GET /identity/grants/{CODE}` zwraca metadane:
   - Nazwa hosta (np. `MacBook-Pro-Tom`, `dev-workstation-01`),
   - Platforma (`linux`, `macos`, `windows`),
   - Kryptograficzny odcisk palca (SHA-256 public key hash).
4. Po zatwierdzeniu zgody przez użytkownika, `POST /identity/approve` tworzy powiązanie tożsamościowe.

### 3. Skanowanie Zasobów Lokalnych (MCP, LLM & Konta AI)

Po sparowaniu operator może uruchomić procedurę `device.scan`:
- **Serwery MCP**: Wykrywa serwery Model Context Protocol skonfigurowane w Claude Desktop, Cursor lub demonach Clonerd.
- **Lokalne Modele LLM**: Skanuje endpointy Ollama (`http://localhost:11434`) i proxy LiteLLM.
- **Konta Narzędzi AI**: Wykrywa tokeny CLI bez ujawniania ich tajnych wartości.

### 4. Unieważnianie (Revocation)

Operator może w dowolnym momencie cofnąć autoryzację urządzenia za pomocą `POST /identity/devices/{device_id}/revoke`, co natychmiast unieważnia tokeny podrzędne i odcina synchronizację.

<!-- docs:section validation -->
## Weryfikacja

1. Test wygenerowania kodu i zapytania o metadane:
   ```bash
   curl -s http://127.0.0.1:8787/identity/grants/TEST-1234 | jq .platform
   ```
2. Test autoryzacji urządzenia:
   ```bash
   pytest tests/test_device_activation.py
   ```

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Wprowadzenie kodu przez nieuprawnioną osobę w oknie ważności.
- **Mitygacja:** Wymóg potwierdzenia tożsamości urządzenia (odcisk klucza) oraz automatyczne wygasanie kodu po 10 minutach.
- **Następny krok:** Wdrożenie uwierzytelniania sprzętowego FIDO2/WebAuthn dla aktywacji urządzeń o wysokich uprawnieniach.
