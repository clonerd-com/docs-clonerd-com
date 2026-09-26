---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "production_cluster_deployment_and_zero_trust",
  "kind": "architecture",
  "version": 1,
  "title": "Architektura Produkcyjna Klastra EU-Spain i Asymetryczny Bastion Zero-Trust (clonerd.com)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-26",
  "source_revision": "1c422be74a2855a3bd08efe6b1c07007de60fe51",
  "priority": "P1",
  "evidence": [
    "docs/ARCHITECTURE/CRITICAL_ATTACK_SURVIVAL_AND_TRAFFIC_SHIFTING.md",
    "docs/ARCHITECTURE/ISOLATED_MANAGEMENT_CONTROL_PLANE_AND_KORU_SURVIVAL.md"
  ]
}
---

# Architektura Produkcyjna Klastra EU-Spain i Asymetryczny Bastion Zero-Trust

<!-- docs:section summary -->
## Cel i rezultat

Oficjalna specyfikacja wdrożenia produkcyjnego floty `clonerd.com` na serwerze dedykowanym w Hiszpanii (`31.70.143.182`), topologii odwrotnego proxy Caddy, asymetrycznej płaszczyzny zarządzania Zero-Trust, automatycznej remediacji Koru oraz powiadamiania o incydentach przez konektory `urirun-mail`:
1. **10 w pełni operacyjnych punktów końcowych (100% 200 OK)**: Architektura routingu, TLS i izolacji mikrousług.
2. **Asymetryczny Bastion Zarządzania**: Całkowita blokada ruchu bocznego (lateral movement) – węzły brzegowe wypychają wyłącznie telemetrię na zewnątrz (outbound-only).
3. **Automatyczny Rurociąg Aktualizacji przez SSH**: Skrypt `cluster/scripts/update-node-remote.sh` z automatycznym testem syntetycznym i natychmiastowym rollbackiem.
4. **Fail-Closed Alerting UriRun**: Powiadamianie właściciela oprogramowania (*Tomasz Sapletta Prototypowanie.pl*) o próbach wtargnięcia i statusie napraw.

<!-- docs:section details -->
## Zakres i rozwiązanie

---

### 1. Topologia Produkcyjna Węzła VPS EU-Spain (`31.70.143.182`)

Węzeł produkcyjny w Hiszpanii obsługuje 10 publicznych domen w warstwie TLS zarządzanej automatycznie przez Caddy:

| Domena | Port Wewnętrzny | Kontener / Usługa | Rola w Ekosystemie |
| :--- | :--- | :--- | :--- |
| **`clonerd.com`** | 80 / 443 | Ingress Caddy | Strona główna (apex landing page), integracja wizualna |
| **`www.clonerd.com`** | 80 / 443 | Ingress Caddy | Certyfikowany alias WWW z zachowaniem reguł SEO |
| **`app.clonerd.com`** | 8889 | `app-clonerd-com` | Główna aplikacja SaaS, pulpit użytkownika i zarządzanie twinami |
| **`api.clonerd.com`** | 8880 | `api-clonerd-com` | REST API, bramka uwierzytelniania, telemetryczny endpoint klastra |
| **`pay.clonerd.com`** | 8882 | `pay-clonerd-com` | Obsługa płatności, faktur i subskrypcji (kontener z `cryptography`) |
| **`docs.clonerd.com`** | 8884 | `docs-clonerd-com` | Portal dokumentacji technicznej, specyfikacje i standardy wellmanifest |
| **`status.clonerd.com`** | 8885 | `status-clonerd-com` | 53-tygodniowy kalendarz uptime, publiczne `/status.json` i `/healthz` |
| **`get.clonerd.com`** | 8886 | `get-clonerd-com` | Pobieralnia binariów CLI, pakietów instalacyjnych i agentów |
| **`sh.clonerd.com`** | 8887 | `sh-clonerd-com` | Dystrybutor skryptu szybkiej instalacji one-liner (`curl -sSL sh.clonerd.com/install.sh`) |
| **`admin.clonerd.com`** | 8888 | Ingress Proxy | Dedykowany panel administracyjny floty i zarządzania klastrem |

---

### 2. Architektura Odwrotnego Proxy (Caddy) i Zabezpieczenia

Plik konfiguracyjny Caddy na węźle produkcyjnym realizuje kluczowe reguły bezpieczeństwa:
- **Automatyczny Let's Encrypt / ZeroSSL**: Certyfikaty z automatycznym odnawianiem dla wszystkich 10 subdomen.
- **WebSocket RFB Pass-Through**: Obsługa bezstratnych strumieni VNC i terminali dla silników Twinerd (`/vnc`, `/ws`).
- **Ochrona Anty-Miningowa**: Nagłówki HTTP `X-Robots-Tag: noindex, noarchive` oraz wdrożenie klauzuli opt-out TDM (Art. 4 ust. 3 Dyrektywy UE 2019/790).
- **Dynamiczne Tłumienie Ataków (Tarpit Shunting)**: Zmasowane żądania ze zidentyfikowanych wektorów ataku są automatycznie kierowane do wolnych buforów tarpitowych bez zakłócania ruchu uwierzytelnionych użytkowników.

---

### 3. Asymetryczny Bastion Kontrolny Zero-Trust

Tradycyjna administracja polegająca na logowaniu się z serwera na serwer lub współdzieleniu kluczy SSH pomiędzy nodami stwarza krytyczne ryzyko ruchu lateralnego (lateral movement). Architektura Clonerd eliminuje to zagrożenie:

```
┌────────────────────────────────┐
│   Zarządca / Bastion Centralny │
│  (http://127.0.0.1:8888)       │
│  - Klucze prywatne SSH Ed25519 │
│  - Kontroler Samonapraw Koru   │
└───────────────┬────────────────┘
                │
                │ Push SSH (port 22, klucz dedykowany, outbound-only)
                ▼
┌────────────────────────────────┐
│      Węzeł Brzegowy (Spain)    │
│  - Brak kluczy do bastionu     │
│  - Jednokierunkowy push metryk │
│  - Kontenery w sieci bridge    │
└────────────────────────────────┘
```

1. **Brak kluczy na węzłach roboczych**: Węzeł w Hiszpanii nie posiada żadnych danych uwierzytelniających umożliwiających dostęp do bastionu ani innych serwerów.
2. **Izolacja sieci kontenerów**: Każda mikrousługa działa w dedykowanej sieci Docker bridge, a porty wewnętrzne (8880-8889) są bindowane wyłącznie na interfejsie lokalnym `127.0.0.1`.
3. **Tripwires naruszenia integralności**: Wszelkie próby modyfikacji plików binarnych silnika Twinerd aktywują mechanizmy anty-debug (`TracerPid != 0`) i natychmiast unieważniają lokalną licencję sprzętową.

---

### 4. Zdalny Skrypt Aktualizacyjny i Konektory UriRun Mail

Dla zachowania pełnej audytowalności i bezprzestojowości wdrożeń, węzeł zarządzający dysponuje dedykowanym skryptem:
- **`cluster/scripts/update-node-remote.sh`**:
  ```bash
  ./cluster/scripts/update-node-remote.sh 31.70.143.182 root /root/clonerd-com
  ```
  Procedura wykonuje:
  1. Pobranie najnowszego zatwierdzonego kodu z gałęzi `main`.
  2. Sprawdzenie spójności baz danych i konfiguracji Caddy.
  3. Przeładowanie kontenerów w trybie rolling restart (`docker compose up -d`).
  4. Weryfikację syntetyczną 10 endpointów HTTP/HTTPS.
  5. W przypadku niepowodzenia – automatyczny natychmiastowy rollback do poprzedniego stanu Git.

- **`cluster/scripts/notify-urirun-email.py`**:
  Wysyłka powiadomień telemetrycznych i alarmów wdrożeniowych za pośrednictwem konektorów pocztowych `urirun-mail` ze statusem incydentu, adresem IP, czasem wykonania i skrótem SHA commita.

---

### 5. Prawa Własności i Licencja

Właścicielem autorskim i dysponentem praw do architektury oraz oprogramowania jest:
**Tomasz Sapletta Prototypowanie.pl**
NIP: 5881918662, REGON: 220665410

Oprogramowanie i dokumentacja objęte są licencją **Proprietary Anti-AI Mining License** (zastrzeżenie praw do eksploracji tekstów i danych pod rygorem odpowiedzialności odszkodowawczej).
