---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "mcp-twinerd-fleet-server",
  "kind": "feature",
  "version": 1,
  "title": "Serwer MCP dla Floty Cyfrowych Bliźniaków Twinerd (mcp-clonerd-com)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-27",
  "source_revision": "247c55205685167ba6dadbef6253f0cdb9f683a2",
  "priority": "P2",
  "evidence": [
    "repo://mcp-clonerd-com/src/mcp_clonerd_com/server.py",
    "repo://mcp-clonerd-com/tests/test_server.py"
  ]
}
---

# Serwer MCP dla Floty Cyfrowych Bliźniaków Twinerd (mcp-clonerd-com)

<!-- docs:section summary -->
## Cel i rezultat

Wdrożenie narzędzi protokołu Model Context Protocol (MCP) w usłudze `mcp-clonerd-com`, umożliwiających agentom AI bezpośredni, bezpieczny odczyt stanu węzłów i telemetrii floty cyfrowych bliźniaków Twinerd.

<!-- docs:section details -->
## Zakres i rozwiązanie

1. **Udostępnione Narzędzia MCP:**
   - `twinerd_fleet_list`: pobranie listy węzłów w klastrze, ich statusu (active/draining/offline) oraz przydzielonych portów.
   - `twinerd_node_status`: szczegółowy odczyt zasobów wybranego węzła (wersja jądra, wolumeny OverlayFS, liczba bliźniaków).
   - `twinerd_telemetry_get`: metryki w czasie rzeczywistym (utylizacja CPU, pamięć RAM, aktywne połączenia noVNC).
2. **Izolacja i Bezpieczeństwo:**
   - Dostęp w trybie read-only, bez możliwości destrukcyjnych zmian w infrastrukturze przez agentów AI.
   - Tryb mock dla lokalnego środowiska deweloperskiego i testów CI.

<!-- docs:section validation -->
## Weryfikacja

Weryfikacja testami jednostkowymi rejestracji narzędzi i odpowiedzi:
```bash
pytest mcp-clonerd-com/tests/test_server.py
```

<!-- docs:section risks -->
## Ryzyka i mitygacja

- **Ryzyko:** Przekroczenie limitów czasu odpowiedzi (timeout) przy odpytywaniu obciążonych węzłów floty.
- **Mitygacja:** Asynchroniczne wykonywanie zapytań z buforem podręcznym (cache TTL 5s) w `mcp_clonerd_com/server.py`.
