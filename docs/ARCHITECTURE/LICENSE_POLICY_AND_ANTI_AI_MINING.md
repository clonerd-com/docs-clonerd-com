---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "license_policy_and_anti_ai_mining",
  "kind": "service",
  "version": 1,
  "title": "Standard Licencjonowania Wellmanifest, Polityka Anty-Mining AI i Matryca Decyzyjna (wellmanifest/license)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-26",
  "source_revision": "d2a81f32a688b1e84d412bcf335e236541d8e87",
  "priority": "P1",
  "evidence": [
    "LICENSE",
    "scripts/PROPRIETARY_ANTI_AI_LICENSE.txt",
    "docs/ARCHITECTURE/SECURITY_AND_ANTI_TAMPER.md"
  ]
}
---

# Standard Licencjonowania Wellmanifest, Polityka Anty-Mining AI i Matryca Decyzyjna (wellmanifest/license)

<!-- docs:section summary -->
## Cel i rezultat

Oficjalna specyfikacja standardu licencjonowania `wellmanifest/license` dla repozytoriów ekosystemu Clonerd/Twinerd. Wprowadza ujednoliconą matrycę decyzyjną oraz dwa profile licencyjne: permisywny **Apache 2.0** dla otwartych bibliotek Pythona oraz restrykcyjny **Proprietary Anti-AI Mining License** dla projektów webowych, aplikacji WWW i systemów prywatnych. Rozwiązanie zapewnia prawną ochronę przed nieautoryzowanym trenowaniem modeli sztucznej inteligencji (LLM, Copilot, Codex, Gemini, Claude) w oparciu o Art. 4 Dyrektywy UE 2019/790.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Dwa Oficjalne Profile Licencyjne w Standardzie `wellmanifest/license`

Standard definiuje dwa rozłączne profile prawne:

```mermaid
flowchart TD
    DECIDE{"Typ Repozytorium i Wskazanie Użytkownika"}

    subgraph P1["Profil 1: Open Source Python Package"]
        APACHE["Licencja Apache License 2.0"]
        PERM["Permisywne użycie, modyfikacja, redystrybucja"]
        PYPI["Pakiety PyPI, publiczne SDK i biblioteki pomocnicze"]
    end

    subgraph P2["Profil 2: Proprietary Web & Anti-AI Mining"]
        PROPR["Clonerd Proprietary & Anti-AI License"]
        TDM["Statutowy TDM Opt-Out (Art. 4 ust. 3 Dyrektywa UE 2019/790)"]
        BAN["Bezwzględny zakaz LLM/AI (Copilot, Codex, Gemini, Claude)"]
        WEB["Projekty webowe, serwisy WWW, platformy SaaS, kody prywatne"]
    end

    DECIDE -- "User wskazał: apache2 LUB otwarta paczka Python" --> P1
    DECIDE -- "User wskazał: proprietary LUB strona WWW / repo prywatne" --> P2
```

---

### 2. Matryca Decyzyjna (Reguły Wyboru i Priorytetyzacja)

Wybór licencji dla nowego lub audytowanego repozytorium podlega ścisłej hierarchii decyzyjnej:

| Warunek / Kryterium Wyboru | Przypisany Profil | Zastosowana Licencja | Identyfikator SPDX |
|:---|:---:|:---:|:---:|
| **1. Jawne wskazanie przez Użytkownika** | Zgodnie z wyborem | Opcja wybrana explicite przez użytkownika | `Apache-2.0` lub `Proprietary` |
| **2. Otwarta, publiczna paczka Pythona (PyPI / SDK)** | `opensource-python` | **Apache License 2.0** | `Apache-2.0` |
| **3. Projekt webowy / Strona WWW (frontend / portale)** | `proprietary-anti-mining` | **Clonerd Proprietary Anti-AI License** | `LicenseRef-Clonerd-Proprietary-Anti-Mining` |
| **4. Repozytorium prywatne / Silnik on-premise / Baza danych** | `proprietary-anti-mining` | **Clonerd Proprietary Anti-AI License** | `LicenseRef-Clonerd-Proprietary-Anti-Mining` |

---

### 3. Dlaczego Apache 2.0 jest stosowany dla otwartych paczek Python?

Dla publicznych bibliotek narzędziowych w Pythonie (np. publiczne konektory, otwarte narzędzia CLI, biblioteki pomocnicze publikowane w indeksie PyPI) stosowana jest licencja **Apache 2.0**:
- Gwarantuje szeroką adopcję w społeczności programistycznej i bezproblemową integrację z projektami trzecimi.
- Zawiera klauzule chroniące przed roszczeniami patentowymi (Patent Grant).
- Ułatwia współpracę z narzędziami automatycznymi w ekosystemie open source.

---

### 4. Ochrona Prawna Projektów Webowych i Prywatnych (Anti-Mining AI)

Dla wszelkich projektów webowych (`app`, `admin`, `user`, `status`, `pay`, `partner`) oraz repozytoriów prywatnych/rdzennych (`twinerd`, `cluster`, `vncguard`) stosowana jest licencja komercyjna uniemożliwiająca legalne wykorzystanie kodu przez twórców modeli LLM na 4 płaszczyznach prawnych:

1. **Uchylenie Praw Otwartego Kodu (All Rights Reserved)**:
   - Kod źródłowy jest poufną własnością intelektualną. Zakaz kopiowania, dekompilacji, publicznego udostępniania i tworzenia prac pochodnych.
2. **Statutowe Zastrzeżenie Praw TDM (Art. 4 ust. 3 Dyrektywy UE 2019/790)**:
   - Unijna Dyrektywa o prawie autorskim na jednolitym rynku cyfrowym pozwala na eksplorację danych (TDM) wyłącznie pod warunkiem, że podmiot praw nie zastrzegł tego w sposób wyraźny i maszynowo czytelny. Standard `wellmanifest/license` formalizuje to zastrzeżenie.
3. **Bezwzględny Zakaz Ingestion, Tokenizacji i Treningu AI**:
   - Klauzula wprost wymienia i delegalizuje wykorzystanie kodu w potokach treningowych, wagach modeli, bazach wektorowych (RAG) i pamięciach podręcznych takich systemów jak: **GitHub Copilot, OpenAI Codex/ChatGPT, Google Gemini, Anthropic Claude, Meta LLaMA, Amazon Titan**.
4. **Klauzula Nieważności Zgód Dorozumianych Platform (Host Terms Preemption)**:
   - Hosting na platformie GitHub nie stanowi zgody na telemetryczne skanowanie kodu ani trenowanie algorytmów przez Microsoft/GitHub.

---

### 5. Maszynowo Czytelna Konfiguracja (`.wellmanifest/license.json`)

Każde repozytorium może zawierać deklaratywny plik metadanych licencyjnych:

```json
{
  "schema": "wellmanifest.license/v1",
  "profile": "proprietary-anti-mining",
  "spdx_id": "LicenseRef-Clonerd-Proprietary-Anti-Mining",
  "policy": {
    "allow_commercial_use": false,
    "allow_open_distribution": false,
    "ai_training_permitted": false,
    "text_and_data_mining_opt_out": true,
    "eu_directive_2019_790_art4_reserved": true,
    "prohibited_ai_systems": [
      "github-copilot",
      "openai-codex",
      "google-gemini",
      "anthropic-claude",
      "meta-llama"
    ]
  },
  "contacts": {
    "legal": "legal@clonerd.com"
  }
}
```

<!-- docs:section validation -->
## Weryfikacja

Zgodność profilu licencyjnego podlega walidacji skryptem:
```bash
./project/governance-check.sh
```
Walidator weryfikuje:
- Obecność pliku `LICENSE`.
- Poprawność klauzul statutowych Art. 4 Dyrektywy UE 2019/790 w projektach prywatnych i webowych.
- Brak konfliktów licencyjnych z bibliotekami zewnętrznymi.

<!-- docs:section risks -->
## Ryzyka i zalecenia

- **Ryzyko:** Scrapowanie przez nieautoryzowane boty AI ignorujące postanowienia licencyjne i pliki `robots.txt`.
- **Mitygacja:** Łączenie ochrony prawnej (`wellmanifest/license`) z technicznymi warstwami ochrony: stripped binarami w Rust (`twinerd`), obfuskacją kodu frontendowego AST oraz utrzymywaniem repozytoriów jako prywatne na GitHubie.
