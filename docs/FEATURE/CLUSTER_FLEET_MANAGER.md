---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "cluster-fleet-manager",
  "kind": "feature",
  "version": 1,
  "title": "Panel Zarządzania Flotą Klastrów i Selektywna Migracja Tenantów",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-27",
  "source_revision": "247c55205685167ba6dadbef6253f0cdb9f683a2",
  "priority": "P1",
  "evidence": [
    "repo://cluster/src/cluster_panel/server.py",
    "repo://tests/test_panel.py"
  ]
}
---

# Panel Zarządzania Flotą Klastrów i Selektywna Migracja Tenantów

<!-- docs:section summary -->
## Cel i rezultat

Wdrożenie centralnego panelu orkiestracji wieloregionalnej floty klastrów (`http://127.0.0.1:8888`), umożliwiającego bezprzestojową migrację poszczególnych użytkowników i organizacji między regionami, bezpośrednią edycję rekordów IP w Cloudflare DNS, automatyczne klonowanie bazy produkcyjnej do cyfrowego bliźniaka staging (`*.local`), cykliczny harmonogram z 1-kliknięciowym rollbackiem oraz audyt zgodności z CIS Linux Benchmark.

<!-- docs:section details -->
## Zakres i rozwiązanie

1. **Wieloregionalna Migracja Najemców:**
   - Wybór regionu źródłowego i docelowego (`vps-eu-spain`, `vps-us-east`).
   - Selektywny eksport danych tenantów do podpisanych archiwów gzip.
   - Dynamiczny traffic-shifter przełączający rekordy DNS A/CNAME w Cloudflare przez API v4.
2. **Cykliczny Harmonogram i Rollback:**
   - Tworzenie migawek CoW przed każdą operacją serwisową.
   - 1-kliknięciowy rollback do ostatniego stabilnego punktu przywracania.
3. **Audyt Bezpieczeństwa CIS Benchmark:**
   - Zautomatyzowane skanowanie reguł firewall (`nftables`), uprawnień plików i konfiguracji jądra `sysctl`.

<!-- docs:section validation -->
## Weryfikacja

Weryfikacja automatyczna oraz testy integracyjne panelu:
```bash
pytest cluster/tests/test_panel.py -k "test_cluster_migration_and_rollback"
```
Potwierdzono poprawny routing zapytań i generowanie paragonów wykonania Paxlet.

<!-- docs:section risks -->
## Ryzyka i mitygacja

- **Ryzyko:** Przerwanie transferu migawki podczas awarii łącza między regionami.
- **Mitygacja:** Transakcyjne aplikowanie zmian; ruch jest przełączany dopiero po pomyślnej weryfikacji sumy kontrolnej SHA-256 w docelowym klastrze.
