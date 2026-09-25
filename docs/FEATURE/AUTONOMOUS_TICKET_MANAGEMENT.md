---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "autonomous_ticket_management_central",
  "kind": "feature",
  "version": 1,
  "title": "Autonomiczny Nadzór i Triage Ticketów (Koru, Planfile i SubLLM)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-25",
  "source_revision": "eb8b52b5f3d80c2581870c307f30ad0751c49bc4",
  "priority": "P1",
  "evidence": ["cluster/src/cluster_panel/server.py", "tests/test_panel.py"]
}
---

# Autonomiczny Nadzór i Triage Ticketów (Koru, Planfile i SubLLM)

<!-- docs:section summary -->
## Cel i rezultat

Opis architektury autonomicznego cyklu życia ticketów użytkowników i deweloperów. System łączy dwukierunkową synchronizację w czasie rzeczywistym narzędzia Planfile z GitHub Issues, analizę bezpieczeństwa SubLLM chroniącą przed prompt injection i atakami na powłokę systemową, atomową dekompozycję zadań oraz egzekucję przez silnik Koru runner.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Składniki Architektury

```mermaid
flowchart TD
    User["Użytkownik / Zgłoszenie GitHub Issue"] --> PlanfileSync["Planfile Sync Engine (co 60s)"]
    PlanfileSync --> SubLLM["SubLLM Security Triage (Fail-Closed)"]
    
    SubLLM -->|Wykryto zagrożenie / Threat Score > 40| Quarantine["Kwarantanna & Alert Manualny"]
    SubLLM -->|Bezpieczny / Threat Score <= 40| Decomposer["Dekompozycja na Pod-Zadania"]
    
    Decomposer --> Communication["Odpowiedź w Tickecie do Użytkownika"]
    Decomposer --> KoruRunner["Koru Runner (koru --queue --loop)"]
    
    subgraph ClusterPanel["Cluster Panel (127.0.0.1:8888)"]
        Toggle["Główny Przełącznik Autonomii On/Off"]
        Logs["Strumień Logów i Błędów Triage"]
    end
    
    Toggle -.-> PlanfileSync
    Toggle -.-> KoruRunner
    SubLLM -.-> Logs
```

### 2. Filtry Bezpieczeństwa SubLLM

Każde zgłoszenie jest analizowane przed dodaniem do kolejki wykonawczej:
1. **Ochrona przed Prompt Injection**: Detekcja fraz typu `ignore previous instructions`, `system prompt override` czy `roleplay bypass`.
2. **Ochrona przed RCE i Eskalacją Uprawnień**: Blokada ciągów powłoki `curl | bash`, `rm -rf`, `sudo`, `cat /etc/shadow` oraz manipulacji kluczami SSH.
3. **Detekcja Wycieków Sekretów**: Skanowanie wzorców kluczy API (`ghp_*`, `sk-*`, `Bearer`).
4. **Punktacja Ryzyka (Threat Score)**: Zgłoszenia z wynikiem powyżej 40 punktów są automatycznie odrzucane z kolejki autonomicznej i wymagają autoryzacji człowieka.

### 3. Dekompozycja i Komunikacja

Złożone zadania są dzielone na 3 atomowe fazy:
- **Specyfikacja**: Kryteria akceptacji i wymagane ścieżki (`allowedPaths`).
- **Implementacja**: Bounded kodowanie w gałęzi ticketowej.
- **Weryfikacja**: Zestaw testów jednostkowych i walidacja governance.

<!-- docs:section validation -->
## Weryfikacja

1. Testy jednostkowe klasyfikatora i syncu:
   ```bash
   PYTHONPATH=src pytest -v tests/test_panel.py -k "ticket_autonomy"
   ```
2. Test podglądu logów i stanu:
   ```bash
   curl -s http://127.0.0.1:8888/api/tickets/autonomy/status | jq .
   ```

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Próba ukrytego ataku prompt injection w postaci wielowierszowego lub kodowanego base64 zgłoszenia.
- **Mitygacja:** Wielowarstwowy dekoder heurystyczny badający również zakodowane ciągi znaków przed analizą LLM.
- **Następny krok:** Wydzielenie wyspecjalizowanego mikroserwisu w projekcie `semcod/*` dedykowanego do ciągłego audytu bezpieczeństwa repozytoriów.
