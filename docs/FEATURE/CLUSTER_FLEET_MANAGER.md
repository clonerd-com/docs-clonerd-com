---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "cluster_fleet_manager_feature",
  "kind": "feature",
  "version": 1,
  "title": "Panel Zarządzania Flotą Klastrów i Selektywna Migracja Tenantów",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-25",
  "source_revision": "eb8b52b5f3d80c2581870c307f30ad0751c49bc4",
  "priority": "P1",
  "evidence": ["cluster/src/cluster_panel/server.py", "tests/test_panel.py"]
}
---

# Panel Zarządzania Flotą Klastrów i Selektywna Migracja Tenantów

<!-- docs:section summary -->
## Cel i rezultat

Wdrożenie centralnego panelu orkiestracji wieloregionalnej floty klastrów (`http://127.0.0.1:8888`), umożliwiającego bezprzestojową migrację poszczególnych użytkowników i organizacji między regionami, bezpośrednią edycję rekordów IP w Cloudflare DNS, automatyczne klonowanie bazy produkcyjnej do cyfrowego bliźniaka staging (`*.local`), cykliczny harmonogram z 1-kliknięciowym rollbackiem oraz audyt zgodności z CIS Linux Benchmark.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Architektura i Zakładki Panelu (`127.0.0.1:8888`)

Panel operacyjny działa w izolacji lokalnej z zachowaniem stanu w adresie URL (`?tab=...&modal=...&server=...`):
- **Tab 1: 🖥️ Węzły & Klastry**: Rejestracja węzłów (Hiszpania / Madryt `31.70.143.182`, Niemcy / Frankfurt, USA / Virginia), edycja adresów IP, podgląd hashów wersji gita oraz healthcheck sond.
- **Tab 2: 👥 Użytkownicy & Migracje**: Selektywna migracja tenantów między klastrami w czasie rzeczywistym z blokadą write-drain i streamingiem danych.
- **Tab 3: ☁️ Cloudflare DNS**: Inline edycja adresów IP i flag proxy dla subdomen produkcyjnych (`app`, `user`, `api`, `proxy`, `status`, `get`).
- **Tab 4: 💾 Backup & Rollback**: Cykliczne kopie SQLite co 60 sekund przez natywne API `con.backup(bck)`, tworzenie snapshotów i natychmiastowe przywracanie stanu z kopią bezpieczeństwa `pre-rollback`.
- **Tab 5: 🛡️ Bezpieczeństwo & Audyt**: 1-kliknięciowe utwardzanie systemu CIS Linux Benchmark oraz dziennik audytu z sumami kryptograficznymi SHA-256.
- **Tab 6: 🤖 Autonomia Ticketów**: Dwukierunkowa synchronizacja Planfile co 60 sekund, SubLLM Security Triage (ochrona przed prompt injection i złośliwymi komendami) oraz pętla wykonawcza Koru runner.

### 2. Separacja Domenowa: `*.local` vs `*.clonerd.com`

- Wersje deweloperskie i testowe korzystają wyłącznie z domeny `.local` (`app.local`, `status.local`, `api.local`, `user.local`), mapowanych w `/etc/hosts` na `127.0.0.1`.
- Domeny produkcyjne (`*.clonerd.com`) kierowane są przez Cloudflare wyłącznie na oficjalne serwery produkcyjne.
- Panel stale audytuje konfigurację `/etc/hosts` i alarmuje w przypadku nieuprawnionych przekierowań.

### 3. Klonowanie Bazy Prod -> Local

Narzędzie `scripts/clone-prod-to-local.sh` pobiera bezpieczny gorący snapshot produkcyjnej bazy danych do `.dev-data/control.sqlite3`, weryfikuje sumy kontrolne i integralność SQLite, pozwalając na testowanie zmian w wiernym środowisku digital twin przed wdrożeniem na serwer w Hiszpanii.

<!-- docs:section validation -->
## Weryfikacja

1. Uruchomienie i testy jednostkowe panelu:
   ```bash
   PYTHONPATH=src pytest -v tests/test_panel.py
   ```
2. Test osiągalności endpointów API:
   ```bash
   curl -s http://127.0.0.1:8888/api/servers | jq .
   curl -s http://127.0.0.1:8888/api/scheduler/status | jq .
   ```

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Przerwanie migracji użytkownika w trakcie transferu danych.
- **Mitygacja:** Transakcyjna dwufazowa komutacja bazy danych z natychmiastowym rollbackiem w razie błędu sieciowego.
- **Następny krok:** Wdrożenie automatycznego wykrywania degradacji węzła i autonomicznej migracji tenantów na klastry zapasowe.
