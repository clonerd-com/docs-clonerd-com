---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "autonomous-ticket-management",
  "kind": "feature",
  "version": 1,
  "title": "Autonomiczny Nadzór i Triage Ticketów (Koru, Planfile i SubLLM)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-27",
  "source_revision": "247c55205685167ba6dadbef6253f0cdb9f683a2",
  "priority": "P1",
  "evidence": [
    "repo://cluster/src/cluster_panel/server.py",
    "repo://tests/test_log_ticket_harvester.py"
  ]
}
---

# Autonomiczny Nadzór i Triage Ticketów (Koru, Planfile i SubLLM)

<!-- docs:section summary -->
## Cel i rezultat

Wdrożenie autonomicznego demona nadzorcy Koru/Paxlet w klastrze, odpowiedzialnego za monitorowanie logów systemowych, automatyczną dekompozycję incydentów na zadania w Planfile oraz ich bezobsługowe rozwiązywanie i weryfikację.

<!-- docs:section details -->
## Zakres i rozwiązanie

1. **Log Harvester (`log_ticket_harvester.py`):**
   - Nasłuchiwanie logów systemd i kontenerów pod kątem anomalii i kodów błędów RFC 7807.
   - Grupowanie powtarzalnych wyjątków w celu eliminacji duplikatów.
2. **SubLLM Security Triage:**
   - Weryfikacja treści zgłoszeń pod kątem prób prompt injection i niebezpiecznych poleceń powłoki.
   - Automatyczna klasyfikacja priorytetu (P0–P3) i generowanie biletów roboczych.
3. **Pętla Autonomiczna Koru:**
   - Wykonywanie biletów z kolejki planfile (`koru --queue --loop`).
   - Weryfikacja jakości regix/pyqual przed publikacją zmian.

<!-- docs:section validation -->
## Weryfikacja

Weryfikacja testami jednostkowymi i cyklem diagnostycznym Koru:
```bash
pytest cluster/tests/test_log_ticket_harvester.py
koru --doctor --project .
```

<!-- docs:section risks -->
## Ryzyka i mitygacja

- **Ryzyko:** Pętla niekontrolowanych modyfikacji kodu przy powtarzających się błędach.
- **Mitygacja:** Ograniczenie maksymalnej liczby prób do 3; po niepowodzeniu bilet jest oznaczany jako zablokowany i wymaga zatwierdzenia przez operatora.
