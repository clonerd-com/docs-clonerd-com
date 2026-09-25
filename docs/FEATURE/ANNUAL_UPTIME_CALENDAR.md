---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "annual_uptime_calendar_central",
  "kind": "feature",
  "version": 1,
  "title": "Publiczny Kalendarz Dostępności (status.clonerd.com) i Wskaźniki DDoS",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-25",
  "source_revision": "eb8b52b5f3d80c2581870c307f30ad0751c49bc4",
  "priority": "P2",
  "evidence": ["status-clonerd-com/openapi.yaml", "status-clonerd-com/README.md"]
}
---

# Publiczny Kalendarz Dostępności (status.clonerd.com) i Wskaźniki DDoS

<!-- docs:section summary -->
## Cel i rezultat

Wdrożenie publicznego pulpitu monitoringu SLA na domenie `https://status.clonerd.com/` wyposażonego w 53-tygodniowy kalendarz dostępności rocznej (GitHub contribution style), precyzyjne kodowanie statusów incydentów oraz maszynowy kontrakt JSON dla audytu platformy.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Wizualizacja Dostępności Rocznej

Siatka kafelków 365 dni zapewnia czytelny podgląd stanu infrastruktury:
- 🟢 **Zielony (`#10b981`) – 100% Dostępności**: Brak jakichkolwiek incydentów, standardowe opóźnienia RTT.
- 🟧 **Pomarańczowy (`#f59e0b`) – Prace Konserwacyjne**: Zaplanowane aktualizacje jądra systemu, restarty procesów lub degradacje łączy zewnętrznych.
- 🟥 **Czerwony (`#ef4444`) – Ataki DDoS & Przerwy**: Ataki odmowy usługi L7/L4 z automatyczną mitygacją przez reguły Cloudflare WAF oraz awarie krytyczne.

### 2. Punkty Końcowe Telemetrii

System publikuje dane w otwartym formacie:
- `GET /status.json` (`schema: wellmanifest.status/v1`): Obiekt telemetryczny zawierający szczegóły incydentów, czas trwania w minutach oraz wskaźniki SLA.
- `GET /healthz`: Szybka sonda żywotności dla systemów zewnętrznych.

<!-- docs:section validation -->
## Weryfikacja

1. Weryfikacja odpowiedzi telemetrycznej:
   ```bash
   curl -s https://status.clonerd.com/status.json | jq .annual_uptime
   ```
2. Test dostępności interfejsu webowego:
   ```bash
   curl -I https://status.clonerd.com/
   ```

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Fałszywe alarmy spowodowane chwilowymi wahaniami sieci lokalnej klienta.
- **Mitygacja:** Weryfikacja statusu na podstawie wielopunktowych prób brzegowych Cloudflare.
- **Następny krok:** Integracja statusu bezpośrednio w górnym pasku nawigacyjnym aplikacji PWA (`app.clonerd.com`).
