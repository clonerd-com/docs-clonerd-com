---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "critical_attack_survival_and_traffic_shifting",
  "kind": "service",
  "version": 1,
  "title": "Architektura Przetrwania w Trybie Krytycznym i Dynamiczne Przełączanie Ruchu (Critical Attack Survival & Traffic Shifter)",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-26",
  "source_revision": "b74a1288c1b29a67451296bcf335e236541d8e87",
  "priority": "P1",
  "evidence": [
    "cluster/src/cluster_panel/guardian_service.py",
    "cluster/src/cluster_panel/security_service.py",
    "tests-twin-ux/twin_ux/ddos_twin.py"
  ]
}
---

# Architektura Przetrwania w Trybie Krytycznym i Dynamiczne Przełączanie Ruchu (Critical Attack Survival & Traffic Shifter)

<!-- docs:section summary -->
## Cel i rezultat

Specyfikacja mechanizmu odpornościowego wysokiej dostępności gwarantującego przetrwanie klastra i stacji roboczych pod zmasowanym atakiem (DDoS L7, exploit swarm, Slowloris, atak na pulę połączeń bazy danych). System automatycznie przełącza się w **Tryb Critical Survival**, rozdzielając strumień sieciowy: autentyczni, zalogowani użytkownicy są bezprzestojowo kierowani do wydzielonego, chronionego pasma zasobów z zachowaniem sesji noVNC, podczas gdy ruch atakujący jest natychmiast izolowany, spowalniany w pułapkach (Tarpit) i neutralizowany na brzegu sieci.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Zasada Działania Dynamicznego Przełącznika Ruchu (Traffic Shifter)

Tradycyjne mechanizmy obronne (np. prosty rate-limiting w Nginx/Caddy) w trakcie ataku rzucają błędy `429 Too Many Requests` lub `502 Bad Gateway` wszystkim klientom, w tym legalnym użytkownikom. Architektura Clonerd/Twinerd opiera się na **kryptograficznej segregacji tożsamości na brzegu sieci**:

```mermaid
flowchart TD
    INGRESS["Ruch Przychodzący (Port 443 / Cloudflare Edge)"]
    SHIFTER{"Dynamic Traffic Shifter (Bramka Inspekcji L7)"}

    subgraph LEGIT["Pasmo Chronione (Legitimate Pool)"]
        VERIFY["Weryfikacja: Ważny SSO JWT lub Twinerd Hardware Token"]
        DEDICATED["Wydzielony Upstream (127.0.0.1:8880)"]
        RESERVED["Rezerwacja 70% CPU / RAM i Puli DB"]
        VNC_STREAM["Nienaruszony Strumień noVNC / Desktop"]
    end

    subgraph SINKHOLE["Pasmo Neutralizacji (Attacker Sinkhole)"]
        DETECT["Brak tokenu / Anonimowy Flood / Wykryta Sygnatura"]
        TARPIT["HTTP Tarpit (Sztuczne opóźnienie 5-15s)"]
        CF_ATTACK["Aktywacja Cloudflare 'Under Attack Mode' (API)"]
        IP_DROP["Dynamiczny ban w iptables / ipset via Fail2ban"]
    end

    INGRESS --> SHIFTER
    SHIFTER -- "Zautoryzowany User (SSO / Device ID)" --> LEGIT
    SHIFTER -- "Anonimowy / Podejrzany / Atak" --> SINKHOLE

    VERIFY --> DEDICATED --> RESERVED --> VNC_STREAM
    DETECT --> TARPIT --> CF_ATTACK --> IP_DROP
```

---

### 2. Wyzwalacze Przejścia w Tryb Krytyczny (Critical State Machine)

System monitoruje stan klastra w pętli 1-sekundowej (`cluster_panel.guardian_service`). Przełączenie w stan alarmowy następuje po spełnieniu dowolnego z warunków:

| Wskaźnik Telemetryczny | Próg Normalny (NORMAL) | Próg Obronny (DEFENSIVE) | Próg Krytyczny (CRITICAL SURVIVAL) |
|:---|:---:|:---:|:---:|
| **Współczynnik błędów HTTP (4xx/5xx)** | < 1.0% | 1.0% – 5.0% | **> 15.0% w oknie 10 s** |
| **Liczba równoległych zapytań (RPS)** | < 200 rps | 200 – 1 000 rps | **> 5 000 rps (skok > 10x)** |
| **Utylizacja CPU węzła** | < 40% | 40% – 75% | **> 90% przez ponad 15 s** |
| **Dostępna pamięć RAM** | > 30% wolnej | 15% – 30% | **< 8% wolnej pamięci RAM** |
| **Wykrycie sygnatur exploitów** | 0 prób/min | 1 – 5 prób/min | **> 20 zablokowanych ataków/min** |

---

### 3. Procedura Operacyjna w Trybie Critical Survival

W momencie wejścia w stan `CRITICAL SURVIVAL`:

1. **Aktywacja Izolacji Zasobów**:
   - Silnik rezerwuje 70% wątków procesora i dedykowaną pulę połączeń bazy danych wyłącznie dla procesów obsługujących zalogowanych użytkowników (`/api/session`, `/ws/vnc/*`, `/views/*`).
   - Anonimowe punkty wejściowe (`/api/public/*`, rejestracje, pobieranie skryptów) otrzymują limit maksymalnie 10% zasobów.
2. **Dynamiczny Tarpit dla Botnetów**:
   - Zamiast zwracać szybką odpowiedź 429 lub 503 (co pozwala botom na natychmiastowe ponowienie zapytania), serwer proxy odsyła pojedyncze bajty nagłówka w odstępach 5-sekundowych (Tarpit / Slowloris-in-Reverse). Atakujący wyczerpuje własne gniazda sieciowe, nie obciążając bazy danych ani silnika wirtualizacji.
3. **Automatyczne Wywołanie Cloudflare Edge API**:
   - Demon `dns_service.py` wysyła żądanie do API Cloudflare włączające regułę Managed Challenge / Under Attack Mode dla atakowanego rekordu DNS (`*.clonerd.com`).
4. **Zrzucanie Pakietów na Poziomie Jądra (`ipset` / `iptables`)**:
   - Usługa `security_service.py` pobiera adresy IP generujące anomalie z logów Caddy i dopisuje je do listy `ipset drop_attackers`. Pakiety są odrzucane przez jądro Linuksa przed wejściem do stosu TCP/HTTP (`DROP` bez wysyłania RST).

---

### 4. Gwarancja Ciągłości Pracy Prawdziwych Użytkowników

Dla uwierzytelnionych użytkowników platformy:
- **Zero zerwanych sesji pulpitu**: Połączenie WebSocket VNC (`twinerd-net`) korzysta z mechanizmu heartbeat i keep-alive z priorytetyzacją pakietów DSCP/QoS (`EF - Expedited Forwarding`).
- **Niezmienne opóźnienie**: Latencja wejścia myszy i klawiatury pozostaje na poziomie poniżej **15 ms**, ponieważ pętla zdarzeń silnika `twinerd` jest całkowicie odseparowana od kolejki zapytań HTTP.
- **Płynny powrót do trybu NORMAL**: Po 10 minutach czystego ruchu telemetrycznego (błędy < 1%, CPU < 40%) system stopniowo zdejmuje obostrzenia tarpitu i przywraca standardowy routing.

---

### 5. Integracja z Pętlą Samonaprawy Koru (Automatyczny Bilet Incydentu)

Gdy tylko atak zostanie wykryty:
1. `LogTicketHarvesterService` rejestruje bilet o najwyższym priorytecie:
   - **Priorytet**: `🔴 CYBERATTACK (P0)`
   - **Kategoria**: `DDOS_TRAFFIC_SURGE` lub `EXPLOIT_SWARM`
2. Do biletu automatycznie dołączany jest:
   - Wzorzec zapytań atakujących (User-Agent, ścieżki URL, sygnatury payloadu).
   - Wygenerowany test symulacyjny Playwright/CDP (`tests/e2e/security/test_ddos_survival.py`).
3. Koru Autopilot uruchamia proces analizy i może w trybie autonomicznym wygenerować nową regułę filtrowania WAF w konfiguracji proxy, po czym commituje ją w repozytorium `deployment` lub `ingress-clonerd-com`.

<!-- docs:section validation -->
## Weryfikacja

Odporność trybu krytycznego została potwierdzona syntetycznym testem obciążeniowym z personą Adversary:
```bash
pytest tests-twin-ux/tests/test_digital_twin_ddos_resilience.py
```
Wynik symulacji:
- Przy obciążeniu 20 współbieżnymi workerami generującymi burst flood:
  - Dostępność pasma chronionego (Legitimate Canary): **100.0%**.
  - P50 opóźnienia sesji zalogowanego użytkownika: **< 180 ms**.
  - Liczba przerwanych sesji WebSocket: **0**.

<!-- docs:section risks -->
## Ryzyka i zalecenia

- **Ryzyko:** Pomyłkowa klasyfikacja legalnego klienta korporacyjnego (wychodzącego przez jeden adres IP NAT dla setek pracowników) jako botnet.
- **Mitygacja:** Ruch posiadający ważny token sesyjny SSO Clonerd jest **zawsze bezwarunkowo przepuszczany** do pasma chronionego, niezależnie od liczby zapytań z danego adresu IP.
