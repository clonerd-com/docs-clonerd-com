---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "annual-uptime-calendar",
  "kind": "feature",
  "version": 1,
  "title": "Publiczny Kalendarz Dostępności (status.clonerd.com)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-27",
  "source_revision": "247c55205685167ba6dadbef6253f0cdb9f683a2",
  "priority": "P2",
  "evidence": [
    "repo://status-clonerd-com/openapi.yaml",
    "repo://status-clonerd-com/src/status_page.py"
  ]
}
---

# Publiczny Kalendarz Dostępności (status.clonerd.com)

<!-- docs:section summary -->
## Cel i rezultat

Wdrożenie całorocznego kalendarza dostępności infrastruktury (53 tygodnie / 365 dni) na publicznej stronie statusu `https://status.clonerd.com/`. Zapewnia pełną transparentność operacyjną, wskaźniki incydentów SLA oraz otwarty endpoint integracyjny JSON.

<!-- docs:section details -->
## Zakres i rozwiązanie

1. **Wizualizacja Uptime Calendar:**
   - 53 kolumny po 7 dni w stylu GitHub Contribution Grid.
   - Kolorystyka: zieleń (100% SLA), pomarańcz (okno serwisowe/degradacja), czerwień (incydent/atak DDoS).
   - Tooltipy informujące o czasie trwania i przyczynie ewentualnych przestojów.
2. **Maszynowe API REST:**
   - Endpoint `GET /status.json` dostarczający ustrukturyzowany rejestr zdarzeń w formacie JSON zgodnym ze specyfikacją OpenAPI.

<!-- docs:section validation -->
## Weryfikacja

Weryfikacja poprawności generowania danych statusu i testy E2E:
```bash
python3 scripts/check-multidomain-e2e.py
curl -sSf https://status.clonerd.com/status.json | jq .status
```

<!-- docs:section risks -->
## Ryzyka i mitygacja

- **Ryzyko:** Przeciążenie endpointu statusowego podczas zmasowanego ataku DDoS na klaster.
- **Mitygacja:** Buforowanie odpowiedzi statycznych na poziomie proxy Caddy i ochrona Cloudflare Edge Cache.
