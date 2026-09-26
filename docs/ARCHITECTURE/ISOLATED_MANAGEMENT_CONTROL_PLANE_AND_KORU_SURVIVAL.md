---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "isolated_management_control_plane_and_koru_survival",
  "kind": "service",
  "version": 1,
  "title": "Architektura Izolowanego Bastionu Zarządzania i Autonomicznego Przetrwania Koru (Zero-Trust Control Plane & Real-Time Koru Remediation)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-26",
  "source_revision": "6f604d3b99a1aa29f76fe15232f0784d0f0df4b1",
  "priority": "P1",
  "evidence": [
    "cluster/src/cluster_panel/maintenance_service.py",
    "cluster/src/cluster_panel/guardian_service.py",
    "cluster/src/cluster_panel/traffic_shifter.py",
    "cluster/scripts/notify-urirun-email.py",
    "cluster/scripts/update-node-remote.sh"
  ]
}
---

# Architektura Izolowanego Bastionu Zarządzania i Autonomicznego Przetrwania Koru (Zero-Trust Control Plane & Real-Time Koru Remediation)

<!-- docs:section summary -->
## Cel i rezultat

Niniejszy dokument definiuje oficjalną architekturę bezpiecznego, odizolowanego wdrożenia Panelu Zarządzania Klastrem (`cluster_panel`, port domyślny `8888`) na dedykowanym serwerze typu **Bastion Zarządczy (Management Control Plane)**. 

Głównym celem jest całkowita eliminacja ryzyka horyzontalnej eskalacji uprawnień (tzw. *lateral movement*) w przypadku skompromitowania któregokolwiek z publicznych węzłów roboczych (np. serwera brzegowego w Hiszpanii `vps-eu-spain`, węzłów LiteLLM czy kontenerów aplikacji). Dodatkowo specyfikacja określa mechanizm natychmiastowego powiadamiania o włamaniach za pośrednictwem modułu pocztowego `urirun-mail` (`urirun connectors`) oraz procedury autonomicznej naprawy w czasie rzeczywistym prowadzone przez silnik **Koru**.

W wyniku wdrożenia tej architektury:
1. Serwery produkcyjne/robocze nie posiadają żadnego dostępu sieciowego ani poświadczeń do serwera zarządzającego.
2. Skompromitowanie węzła roboczego (uzyskanie uprawnień `root` przez intruza) daje mu dostęp wyłącznie do lokalnego, nietrwałego kontenera/węzła – zero możliwości przejęcia panelu kontrolnego ani innych maszyn.
3. Serwer zarządzający w czasie rzeczywistym monitoruje telemetrię, wykrywa anomalia/ataki i autonomicznie odcina intruza, przełączając ruch użytkowników na czyste bliźniacze instancje (Twin) za pomocą Koru.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Model Zagrożeń i Asymetryczna Topologia Zero-Trust

Tradycyjna architektura, w której panel zarządzania uruchomiony jest na tej samej maszynie co publiczne serwisy HTTP lub posiada otwarte dwukierunkowe tunele do węzłów roboczych, naraża całą infrastrukturę na natychmiastowe przejęcie w razie podatności RCE w aplikacjach brzegowych.

W architekturze Clonerd wprowadzono **Asymetryczną Topologię Kontrolną**:

```
+-----------------------------------------------------------------------------------+
|               DEDYKOWANY BASTION ZARZĄDZANIA (Management Plane)                   |
|                                                                                   |
|  - Cluster Panel (FastAPI / Vue 3 Dashboard) -> localhost:8888                    |
|  - Koru Autonomous Engine (koru-engine, guardian_service)                         |
|  - Urirun-Mail Dispatcher (email://approved-recipients/...)                       |
|  - Ścisła zapora: BRAK publicznych portów (dostęp wyłącznie mTLS/WireGuard)       |
|  - Ed25519 Klucze Wdrożeniowe (Outbound-Only)                                     |
+-----------------------------------------+-----------------------------------------+
                                          |
                        Outbound SSH / mTLS Push (Jednokierunkowy)
                                          |
            +-----------------------------+-----------------------------+
            |                                                           |
            v                                                           v
+-------------------------------+                           +-------------------------------+
|  WĘZEŁ PRODUKCYJNY A          |                           |  WĘZEŁ PRODUKCYJNY B          |
|  (np. Hiszpania vps-eu-spain) |                           |  (np. Niemcy standby)         |
|                               |                           |                               |
|  - Caddy Edge Reverse Proxy   |                           |  - Caddy Edge Reverse Proxy   |
|  - Docker (app, api, litellm) |                           |  - Docker (app, api, litellm) |
|  - Twinerd Guard (Rust/C-ABI) |                           |  - Twinerd Guard (Rust/C-ABI) |
|  - CIS Audit & Tarpit Probes  |                           |  - CIS Audit & Tarpit Probes  |
|                               |                           |                               |
|  [!] ZERO kluczy do Bastionu  |                           |  [!] ZERO kluczy do Bastionu  |
|  [!] ZERO uprawnień do innych |                           |  [!] ZERO uprawnień do innych |
+-------------------------------+                           +-------------------------------+
```

#### Kluczowe zasady asymetrii:
- **Brak połączeń przychodzących do Bastionu:** Bastion Zarządczy nie nasłuchuje na żadnym publicznym adresie IP. Administrator łączy się z panelem `http://localhost:8888` za pośrednictwem prywatnego tunelu WireGuard / Tailscale lub sesji SSH port forwarding (`ssh -L 8888:127.0.0.1:8888 bastion`).
- **Jednokierunkowy wektor sterowania (Push Only):** Wszystkie operacje (wdrożenia, migracje, aktualizacje, polecenia naprawcze) są inicjowane wyłącznie przez Bastion w kierunku węzłów roboczych przez dedykowany klucz SSH Ed25519 z wymuszoną restrykcją `command=""` lub uprawnieniami w `/etc/sudoers.d/clonerd-bastion`.
- **Zero poświadczeń zwrotnych:** Na węzłach produkcyjnych (`vps-eu-spain` itp.) nie ma ani jednego klucza prywatnego, tokena API panelu ani hasła pozwalającego na nawiązanie sesji do Bastionu.
- **Kwarantanna sieciowa:** Reguły zapory `ufw` na węzłach produkcyjnych uniemożliwiają nawiązywanie połączeń wychodzących do sieci zarządzającej (blokada podsieci zarządzającej Bastionu).

---

### 2. Wykrywanie Włamań i Strumień Telemetryczny w Czasie Rzeczywistym

Węzły robocze wyposażone są w zestaw czujników pasywnych i pułapek (Honeypot Tokens), które raportują incydenty do Bastionu:
1. **L7 Caddy Tarpit & Rate-Limiting Triggers:**
   Caddy rejestruje zmasowane skanowania podatności (np. próby pobierania `.env`, `wp-login.php`, exploity RCE na LiteLLM) i natychmiast wrzuca adresy atakujących do tarpitu (opóźnienie odpowiedzi 30s) oraz emituje zdarzenie do kolejki telemetrii.
2. **CIS Daemon & Linux Tripwires (`cis_daemon.py`):**
   Demon CIS monitoruje w pętli:
   - Integralność binariów systemowych oraz biblioteki C-ABI `libtwinerd_guard.so`.
   - Modyfikacje w plikach autoryzacyjnych (`/root/.ssh/authorized_keys`, `/etc/passwd`).
   - Pojawienie się nowych procesów z atrybutem `TracerPid != 0` (próby debugowania lub wstrzykiwania kodu przez ptrace).
3. **Kryptograficzne Pułapki Honeypot:**
   W systemie plików umieszczone są fałszywe pliki poświadczeń (np. `.aws/credentials_canary`, nieużywane klucze bazodanowe). Dostęp do tych plików generuje natychmiastowy twardy alarm o obecności intruza na dysku.

---

### 3. Autonomiczne Przetrwanie i Naprawa w Czasie Rzeczywistym przez Koru

Po wykryciu włamaniu lub skompromitowania węzła, silnik **Koru (`koru-engine`)** uruchamia 4-fazowy protokół natychmiastowej samoobrony:

```mermaid
sequenceDiagram
    autonumber
    participant Attacker as Wektor Ataku / Intruz
    participant Node as Węzeł Roboczy (Spain)
    participant Koru as Koru Engine (Bastion)
    participant Caddy as Cloudflare / Caddy Edge
    participant Mail as urirun-mail Dispatcher

    Attacker->>Node: Próba exploita / Naruszenie tripwire
    Node-->>Koru: Emisja alarmu telemetrycznego (CRITICAL)
    Koru->>Mail: Wysyłka natychmiastowego alertu o włamaniu
    Note over Koru,Caddy: Faza 1: Przełączenie ruchu użytkowników
    Koru->>Caddy: Dynamic Traffic Shifter -> Re-route do Twin / Bunker
    Note over Koru,Node: Faza 2: Izolacja węzła i zrzut pamięci
    Koru->>Node: SSH: ufw default deny outgoing, docker pause
    Koru->>Node: Zrzut pamięci RAM & logów kontenera (Forensics)
    Note over Koru,Node: Faza 3: Odrzucenie zatrutych warstw CoW
    Koru->>Node: Usunięcie kontenera, rollback migawek (OverlayFS)
    Koru->>Node: Rebuild z czystego repozytorium git + weryfikacja sum SHA256
    Note over Koru,Caddy: Faza 4: Weryfikacja E2E i przywrócenie ruchu
    Koru->>Node: Uruchomienie pre-flight Digital Twin & E2E probe
    Koru->>Caddy: Przywrócenie routingu do oczyszczonego węzła
    Koru->>Mail: Raport końcowy z pomyślnej remediacji
```

#### Szczegółowy przebieg fazy ratunkowej:
1. **Faza 1: Odcięcie Użytkowników od Wektora Ataku (Dynamic Traffic Shifter):**
   Zanim intruz zdoła wykraść sesje lub zatruć bazę danych, moduł `traffic_shifter.py` zmienia routing na poziomie DNS (Cloudflare API) lub Caddy reverse proxy, kierując 100% autentycznych sesji użytkowników do zapasowego węzła lub w tryb „Bunker Mode” (statyczny cache read-only).
2. **Faza 2: Twarda Izolacja i Forensyka:**
   Koru wykonuje przez bezpieczne SSH polecenie kwarantanny:
   ```bash
   # Natychmiastowe odcięcie intruza od Internetu (brak możliwości pobrania payloadu czy C2)
   ufw default deny outgoing
   # Zamrożenie podejrzanych procesów i kontenerów
   docker pause clonerd-app-1 clonerd-litellm-1
   # Zrzut logów i snapshotu bazy tenantów WAL
   python3 -m cluster_panel.tenant_backup_service --quarantine
   ```
3. **Faza 3: Atomowe Oczyszczenie (CoW Discard & Re-deploy):**
   Dzięki architekturze Copy-on-Write (OverlayFS) w silniku Twinerd i kontenerach Docker, skażona warstwa zapisu jest natychmiast niszczona (`docker rm -f`). Następuje odtworzenie węzła z czystych, podpisanych kryptograficznie obrazów i zweryfikowanej bazy ze snapshotu pre-incident.
4. **Faza 4: Weryfikacja i Przywrócenie:**
   Koru wykonuje 7-stopniowy syntetyczny test E2E (`run_live_server_e2e`). Gdy wskaźnik zaufania osiągnie 100%, ruch produkcyjny powraca na węzeł.

---

### 4. System Powiadamiania Email (`urirun-mail` z `urirun connectors`)

System powiadamiania o wdrożeniach i incydentach bezpieczeństwa wykorzystuje architekturę `urirun-connectors`:
- **Główny silnik:** `email://approved-recipients/message/command/send` realizowany przez wtyczkę `urirun_connector_approved_recipient_email`. Zapewnia rygorystyczną walidację białej listy odbiorców, asynchroniczny podpis Planfile i ochronę przed spoofingiem.
- **Bezpieczny silnik zapasowy (SMTP TLS):** Bezpośrednia komunikacja SMTP z szyfrowaniem TLS 1.3 / STARTTLS.
- **Bufor lokalny (Fail-Closed Audit Spooling):** W przypadku całkowitego braku łączności sieciowej, alerty są kolejkowane na dysku w formacie JSON (`/tmp/clonerd_email_spool/`) wraz z podpisem SHA-256.

Dyspozytor dostępny jest pod ścieżką:
```bash
PATH="/home/tom/miniconda3/bin:$PATH" python3 cluster/scripts/notify-urirun-email.py \
  --to "admin@clonerd.com" \
  --subject "Pomyślna aktualizacja węzła vps-eu-spain" \
  --type "update" \
  --ticket-id "TGT-020"
```

---

### 5. Zautomatyzowany Skrypt Zdalnej Aktualizacji przez SSH (`update-node-remote.sh`)

Do zarządzania zdalnymi serwerami produkcyjnymi służy skrypt:
`cluster/scripts/update-node-remote.sh`

#### Parametry wywołania:
- `--server <id|host>`: ID serwera z konfiguracji klastra (np. `vps-eu-spain`) lub bezpośredni adres IP/host.
- `--user <user>`: Użytkownik SSH (domyślnie: `root`).
- `--key <path>`: Ścieżka do klucza SSH (domyślnie: `~/.ssh/id_ed25519`).
- `--target-dir <path>`: Katalog docelowy na serwerze (domyślnie: `/opt/clonerd`).
- `--email <address>`: Adres e-mail do wysyłki raportu przez `urirun-mail`.
- `--skip-sync`: Pomija synchronizację plików repozytorium.
- `--skip-rust`: Pomija synchronizację i instalację binariów Rust/C-ABI.
- `--skip-docker`: Pomija restart i budowanie kontenerów.
- `--skip-doctor`: Pomija uruchomienie diagnostyki `doctor.sh`.
- `--dry-run`: Tryb testowy bez wprowadzania zmian.

#### Przykłady użycia:
```bash
# Pełna bezpieczna aktualizacja serwera w Hiszpanii z powiadomieniem e-mail:
./cluster/scripts/update-node-remote.sh \
  --server vps-eu-spain \
  --email admin@clonerd.com

# Szybka aktualizacja wyłącznie binariów i restart serwisów:
./cluster/scripts/update-node-remote.sh \
  --server 31.70.143.182 \
  --skip-sync \
  --email alerts@clonerd.com
```

<!-- docs:section validation -->
## Weryfikacja

Zgodność specyfikacji i poprawność mechanizmów weryfikowana jest poleceniami:
```bash
# 1. Weryfikacja polityki zarządzania dokumentacją:
./project/governance-check.sh

# 2. Test dyspozytora urirun-mail:
PATH="/home/tom/miniconda3/bin:$PATH" python3 cluster/scripts/notify-urirun-email.py \
  --to "admin@clonerd.com" \
  --subject "Test weryfikacyjny" \
  --type "security"

# 3. Test zdalnego sprawdzania węzła:
./cluster/scripts/update-node-remote.sh --server vps-eu-spain --dry-run
```

<!-- docs:section risks -->
## Ryzyka i mitygacja

- **Ryzyko:** Zablokowanie klucza SSH Bastionu podczas ataku brute-force na węzeł roboczy.
  - *Mitygacja:* Dedykowany port SSH dla Bastionu, reguły `fail2ban` z nielimitowanym whitelistowaniem adresu IP Bastionu oraz redundantny dostęp przez konsolę OOB/VNC dostawcy VPS.
- **Ryzyko:** Opóźnienie powiadomień e-mail w trakcie zmasowanego ataku sieciowego (DDoS).
  - *Mitygacja:* Mechanizm kolejkowania lokalnego (Spool) w `/tmp/clonerd_email_spool/` oraz redundantna wysyłka przez urirun connector oraz webhooki awaryjne.
- **Ryzyko:** Zablokowanie ruchu legalnych użytkowników podczas fałszywego alarmu (False Positive).
  - *Mitygacja:* Trzystopniowa weryfikacja anomalii (próg zaufania < 80% wymagany do uruchomienia procedury kwarantanny, zachowanie 70% zasobów dla pasma uwierzytelnionych użytkowników SSO).
