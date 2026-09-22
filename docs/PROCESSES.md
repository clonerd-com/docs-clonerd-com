# Katalog Procedur i Procesów Systemowych Clonerd (`proc://`)

Niniejszy dokument stanowi kompletny rejestr wszystkich **34 procedur operacyjnych** platformy Clonerd.
Każda funkcja w systemie jest jednoznacznie identyfikowana przez kanoniczny **URI procesu** (`proc://...`) oraz powiązany **URN implementacji w kodzie** (`urn:clonerd:code:js:...`).

Gwarantuje to pełną identyfikowalność, sterowalność przez agentów AI w trybie **AUTO** oraz bezpieczeństwo zmian w oparciu o model **Planfile**.

---

## 1. Indeks Procedur i Akcji CQRS

| Akcja | URI Procesu | URN Kodu | Widoki | Kontekst |
|---|---|---|---|---|
| [`address.set`](#proc-clonerd-dev-cmd-address-set-v1) | `proc://clonerd.dev/cmd/address/set/v1` | `urn:clonerd:code:js:actions:hosts#setAddress` | [`hosts`](views/hosts.md) | `WORK` |
| [`auth.password`](#proc-clonerd-dev-cmd-auth-password-v1) | `proc://clonerd.dev/cmd/auth/password/v1` | `urn:clonerd:code:js:actions:auth#changePassword` | [`settings`](views/settings.md) | `CONFIG` |
| [`auth.profile`](#proc-clonerd-dev-cmd-auth-profile-v1) | `proc://clonerd.dev/cmd/auth/profile/v1` | `urn:clonerd:code:js:actions:auth#updateProfile` | [`settings`](views/settings.md) | `CONFIG` |
| [`chat.toggle`](#proc-clonerd-dev-cmd-chat-toggle-v1) | `proc://clonerd.dev/cmd/chat/toggle/v1` | `urn:clonerd:code:js:actions:chat#toggleChat` | [`overview`](views/overview.md) | `WORK` |
| [`collection.detail`](#proc-clonerd-dev-cmd-collection-detail-v1) | `proc://clonerd.dev/cmd/collection/detail/v1` | `urn:clonerd:code:js:actions:collection#showDetail` | [`audit`](views/audit.md) | `MANAGER` |
| [`collection.tab`](#proc-clonerd-dev-cmd-collection-tab-v1) | `proc://clonerd.dev/cmd/collection/tab/v1` | `urn:clonerd:code:js:actions:collection#switchTab` | [`accounts`](views/accounts.md) | `WORK` |
| [`device.scan`](#proc-clonerd-dev-cmd-device-scan-v1) | `proc://clonerd.dev/cmd/device/scan/v1` | `urn:clonerd:code:js:actions:platform#scanDevice` | [`overview`](views/overview.md) | `WORK` |
| [`pair-approve.submit`](#proc-clonerd-dev-cmd-pair-approve-v1) | `proc://clonerd.dev/cmd/pair/approve/v1` | `urn:clonerd:code:js:actions:auth#pairApprove` | [`devices`](views/devices.md) | `WORK` |
| [`pair-check.submit`](#proc-clonerd-dev-cmd-pair-check-v1) | `proc://clonerd.dev/cmd/pair/check/v1` | `urn:clonerd:code:js:actions:auth#pairCheck` | [`devices`](views/devices.md) | `WORK` |
| [`plan.review`](#proc-clonerd-dev-cmd-plan-review-v1) | `proc://clonerd.dev/cmd/plan/review/v1` | `urn:clonerd:code:js:actions:collection#reviewPlan` | [`plans`](views/plans.md) | `MANAGER` |
| [`planfile.import`](#proc-clonerd-dev-cmd-planfile-import-v1) | `proc://clonerd.dev/cmd/planfile/import/v1` | `urn:clonerd:code:js:actions:planfile#import` | [`plans`](views/plans.md) | `MANAGER` |
| [`planfile.load`](#proc-clonerd-dev-cmd-planfile-load-v1) | `proc://clonerd.dev/cmd/planfile/load/v1` | `urn:clonerd:code:js:actions:planfile#load` | [`manager`](views/manager.md), [`plans`](views/plans.md) | `MANAGER` |
| [`platform.add`](#proc-clonerd-dev-cmd-platform-add-v1) | `proc://clonerd.dev/cmd/platform/add/v1` | `urn:clonerd:code:js:actions:platform#addRecord` | [`teams`](views/teams.md) | `MANAGER` |
| [`platform.delete`](#proc-clonerd-dev-cmd-platform-delete-v1) | `proc://clonerd.dev/cmd/platform/delete/v1` | `urn:clonerd:code:js:actions:platform#deletePayment` | [`connectors`](views/connectors.md), [`payments`](views/payments.md) | `BILLING`, `MANAGER` |
| [`platform.edit`](#proc-clonerd-dev-cmd-platform-edit-v1) | `proc://clonerd.dev/cmd/platform/edit/v1` | `urn:clonerd:code:js:actions:platform#editAddress` | [`teams`](views/teams.md), [`billing_address`](views/billing_address.md) | `BILLING`, `MANAGER` |
| [`platform.open`](#proc-clonerd-dev-cmd-platform-open-v1) | `proc://clonerd.dev/cmd/platform/open/v1` | `urn:clonerd:code:js:actions:platform#openDetails` | [`services`](views/services.md), [`orders`](views/orders.md) | `BILLING`, `WORK` |
| [`platform.status-set`](#proc-clonerd-dev-cmd-platform-status-v1) | `proc://clonerd.dev/cmd/platform/status/v1` | `urn:clonerd:code:js:actions:platform#setStatus` | [`connectors`](views/connectors.md), [`invoices`](views/invoices.md) | `BILLING`, `MANAGER` |
| [`preferences.save`](#proc-clonerd-dev-cmd-preferences-save-v1) | `proc://clonerd.dev/cmd/preferences/save/v1` | `urn:clonerd:code:js:actions:settings#savePrefs` | [`settings`](views/settings.md) | `CONFIG` |
| [`project.set`](#proc-clonerd-dev-cmd-project-set-v1) | `proc://clonerd.dev/cmd/project/set/v1` | `urn:clonerd:code:js:actions:projects#set` | [`accounts`](views/accounts.md) | `WORK` |
| [`projects.fetch`](#proc-clonerd-dev-cmd-projects-fetch-v1) | `proc://clonerd.dev/cmd/projects/fetch/v1` | `urn:clonerd:code:js:actions:projects#fetch` | [`accounts`](views/accounts.md) | `WORK` |
| [`pwa.install`](#proc-clonerd-dev-cmd-pwa-install-v1) | `proc://clonerd.dev/cmd/pwa/install/v1` | `urn:clonerd:code:js:actions:platform#installPwa` | [`downloads`](views/downloads.md) | `CONFIG` |
| [`record.delete`](#proc-clonerd-dev-cmd-record-delete-v1) | `proc://clonerd.dev/cmd/record/delete/v1` | `urn:clonerd:code:js:actions:collection#deleteRecord` | [`accounts`](views/accounts.md) | `WORK` |
| [`record.save`](#proc-clonerd-dev-cmd-record-save-v1) | `proc://clonerd.dev/cmd/record/save/v1` | `urn:clonerd:code:js:actions:collection#saveRecord` | [`accounts`](views/accounts.md) | `WORK` |
| [`replay`](#proc-clonerd-dev-cmd-replay-start-v1) | `proc://clonerd.dev/cmd/replay/start/v1` | `urn:clonerd:code:js:actions:diagnostics#startReplay` | [`diagnostics`](views/diagnostics.md) | `CONFIG` |
| [`service.ping`](#proc-clonerd-dev-cmd-service-ping-v1) | `proc://clonerd.dev/cmd/service/ping/v1` | `urn:clonerd:code:js:actions:platform#pingService` | [`services`](views/services.md) | `WORK` |
| [`sync.push`](#proc-clonerd-dev-cmd-sync-push-v1) | `proc://clonerd.dev/cmd/sync/push/v1` | `urn:clonerd:code:js:actions:sync#pushChanges` | [`sync`](views/sync.md) | `CONFIG` |
| [`sync.resolve`](#proc-clonerd-dev-cmd-sync-resolve-v1) | `proc://clonerd.dev/cmd/sync/resolve/v1` | `urn:clonerd:code:js:actions:sync#resolveConflict` | [`sync`](views/sync.md) | `CONFIG` |
| [`twin.heal`](#proc-clonerd-dev-cmd-twin-heal-v1) | `proc://clonerd.dev/cmd/twin/heal/v1` | `urn:clonerd:code:js:actions:platform#healTwin` | [`hosts`](views/hosts.md) | `WORK` |
| [`twin.open`](#proc-clonerd-dev-cmd-twin-open-v1) | `proc://clonerd.dev/cmd/twin/open/v1` | `urn:clonerd:code:js:actions:platform#openTwin` | [`overview`](views/overview.md), [`hosts`](views/hosts.md) | `WORK` |
| [`layout.set`](#proc-clonerd-dev-cmd-ui-layout-v1) | `proc://clonerd.dev/cmd/ui/layout/v1` | `urn:clonerd:code:js:actions:navigation#setLayout` | [`settings`](views/settings.md) | `CONFIG` |
| [`mode.set`](#proc-clonerd-dev-cmd-ui-mode-v1) | `proc://clonerd.dev/cmd/ui/mode/v1` | `urn:clonerd:code:js:actions:navigation#setMode` | [`overview`](views/overview.md), [`manager`](views/manager.md) | `MANAGER`, `WORK` |
| [`theme.set`](#proc-clonerd-dev-cmd-ui-theme-v1) | `proc://clonerd.dev/cmd/ui/theme/v1` | `urn:clonerd:code:js:actions:navigation#setTheme` | [`settings`](views/settings.md) | `CONFIG` |
| [`uri.open`](#proc-clonerd-dev-cmd-uri-open-v1) | `proc://clonerd.dev/cmd/uri/open/v1` | `urn:clonerd:code:js:actions:navigation#openURI` | [`registry`](views/registry.md) | `CONFIG` |
| [`view.open`](#proc-clonerd-dev-cmd-view-open-v1) | `proc://clonerd.dev/cmd/view/open/v1` | `urn:clonerd:code:js:actions:navigation#openView` | [`overview`](views/overview.md), [`billing`](views/billing.md) | `BILLING`, `WORK` |

---

## 2. Szczegółowe Karty Procedur i Procesów

### <a id="proc-clonerd-dev-cmd-address-set-v1"></a> address.set (`proc://clonerd.dev/cmd/address/set/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/address/set/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:hosts#setAddress`  
> **Kontekst roboczy:** `WORK`  
> **Wymagane role:** `admin`, `team`  
> **Powiązane widoki:** **Hosty i Maszyny** ([`view=hosts`](views/hosts.md))  

**Opis działania:**  
Automatyczne uzupełnienie adresu hosta na podstawie wykrytego węzła

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (hosts)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [address.set]
    UI->>CQRS: dispatch('address.set', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/address/set/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:hosts#setAddress)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-auth-password-v1"></a> auth.password (`proc://clonerd.dev/cmd/auth/password/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/auth/password/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:auth#changePassword`  
> **Kontekst roboczy:** `CONFIG`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Ustawienia** ([`view=settings`](views/settings.md))  

**Opis działania:**  
Bezpieczna aktualizacja hasła do konta

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (settings)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [auth.password]
    UI->>CQRS: dispatch('auth.password', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/auth/password/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:auth#changePassword)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-auth-profile-v1"></a> auth.profile (`proc://clonerd.dev/cmd/auth/profile/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/auth/profile/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:auth#updateProfile`  
> **Kontekst roboczy:** `CONFIG`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Ustawienia** ([`view=settings`](views/settings.md))  

**Opis działania:**  
Zmiana wyświetlanej nazwy konta

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (settings)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [auth.profile]
    UI->>CQRS: dispatch('auth.profile', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/auth/profile/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:auth#updateProfile)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-chat-toggle-v1"></a> chat.toggle (`proc://clonerd.dev/cmd/chat/toggle/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/chat/toggle/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:chat#toggleChat`  
> **Kontekst roboczy:** `WORK`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Przegląd** ([`view=overview`](views/overview.md))  

**Opis działania:**  
Otwarcie lub zwinięcie bocznego panelu asystenta / czatu

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (overview)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [chat.toggle]
    UI->>CQRS: dispatch('chat.toggle', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/chat/toggle/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:chat#toggleChat)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-collection-detail-v1"></a> collection.detail (`proc://clonerd.dev/cmd/collection/detail/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/collection/detail/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:collection#showDetail`  
> **Kontekst roboczy:** `MANAGER`  
> **Wymagane role:** `admin`, `billing`  
> **Powiązane widoki:** **Audyt operacji** ([`view=audit`](views/audit.md))  

**Opis działania:**  
Wgląd w szczegółowe metadane zdarzenia audytowego

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (audit)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [collection.detail]
    UI->>CQRS: dispatch('collection.detail', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/collection/detail/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:collection#showDetail)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-collection-tab-v1"></a> collection.tab (`proc://clonerd.dev/cmd/collection/tab/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/collection/tab/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:collection#switchTab`  
> **Kontekst roboczy:** `WORK`  
> **Wymagane role:** `admin`, `team`  
> **Powiązane widoki:** **Moje nerdy (Digital Twins)** ([`view=accounts`](views/accounts.md))  

**Opis działania:**  
Przełączanie widoku między kafelkami, tabelą a dodawaniem

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (accounts)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [collection.tab]
    UI->>CQRS: dispatch('collection.tab', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/collection/tab/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:collection#switchTab)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-device-scan-v1"></a> device.scan (`proc://clonerd.dev/cmd/device/scan/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/device/scan/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:platform#scanDevice`  
> **Kontekst roboczy:** `WORK`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Przegląd** ([`view=overview`](views/overview.md))  

**Opis działania:**  
Skanowanie lokalnego środowiska w poszukiwaniu agentów, profili i MCP

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (overview)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [device.scan]
    UI->>CQRS: dispatch('device.scan', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/device/scan/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:platform#scanDevice)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-pair-approve-v1"></a> pair-approve.submit (`proc://clonerd.dev/cmd/pair/approve/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/pair/approve/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:auth#pairApprove`  
> **Kontekst roboczy:** `WORK`  
> **Wymagane role:** `admin`, `team`  
> **Powiązane widoki:** **Urządzenia** ([`view=devices`](views/devices.md))  

**Opis działania:**  
Zatwierdzenie dodania urządzenia do tożsamości użytkownika

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (devices)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [pair-approve.submit]
    UI->>CQRS: dispatch('pair-approve.submit', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/pair/approve/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:auth#pairApprove)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-pair-check-v1"></a> pair-check.submit (`proc://clonerd.dev/cmd/pair/check/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/pair/check/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:auth#pairCheck`  
> **Kontekst roboczy:** `WORK`  
> **Wymagane role:** `admin`, `team`  
> **Powiązane widoki:** **Urządzenia** ([`view=devices`](views/devices.md))  

**Opis działania:**  
Weryfikacja wprowadzonego kodu parowania nowego urządzenia

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (devices)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [pair-check.submit]
    UI->>CQRS: dispatch('pair-check.submit', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/pair/check/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:auth#pairCheck)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-plan-review-v1"></a> plan.review (`proc://clonerd.dev/cmd/plan/review/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/plan/review/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:collection#reviewPlan`  
> **Kontekst roboczy:** `MANAGER`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Plany wykonania (Planfile)** ([`view=plans`](views/plans.md))  

**Opis działania:**  
Przejście do szczegółowego przeglądu diffa planu

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (plans)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [plan.review]
    UI->>CQRS: dispatch('plan.review', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/plan/review/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:collection#reviewPlan)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-planfile-import-v1"></a> planfile.import (`proc://clonerd.dev/cmd/planfile/import/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/planfile/import/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:planfile#import`  
> **Kontekst roboczy:** `MANAGER`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Plany wykonania (Planfile)** ([`view=plans`](views/plans.md))  

**Opis działania:**  
Konwersja ticketa na plan Clonerd do zatwierdzenia

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (plans)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [planfile.import]
    UI->>CQRS: dispatch('planfile.import', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/planfile/import/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:planfile#import)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-planfile-load-v1"></a> planfile.load (`proc://clonerd.dev/cmd/planfile/load/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/planfile/load/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:planfile#load`  
> **Kontekst roboczy:** `MANAGER`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Manager: Projekty i Tickety** ([`view=manager`](views/manager.md)), **Plany wykonania (Planfile)** ([`view=plans`](views/plans.md))  

**Opis działania:**  
Pobranie zadań ze sprintów GitHub / Jira / .planfile / Wczytanie zadań do wykonania ze sprintu

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (manager, plans)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [planfile.load]
    UI->>CQRS: dispatch('planfile.load', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/planfile/load/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:planfile#load)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-platform-add-v1"></a> platform.add (`proc://clonerd.dev/cmd/platform/add/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/platform/add/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:platform#addRecord`  
> **Kontekst roboczy:** `MANAGER`  
> **Wymagane role:** `admin`, `billing`  
> **Powiązane widoki:** **Zespoły** ([`view=teams`](views/teams.md))  

**Opis działania:**  
Otwarcie formularza tworzenia nowego zespołu

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (teams)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [platform.add]
    UI->>CQRS: dispatch('platform.add', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/platform/add/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:platform#addRecord)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-platform-delete-v1"></a> platform.delete (`proc://clonerd.dev/cmd/platform/delete/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/platform/delete/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:platform#deletePayment`  
> **Kontekst roboczy:** `BILLING` `MANAGER`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Połączenia API** ([`view=connectors`](views/connectors.md)), **Konfiguracja Płatności** ([`view=payments`](views/payments.md))  

**Opis działania:**  
Usunięcie zarejestrowanego połączenia / Usunięcie zarejestrowanej karty

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (connectors, payments)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [platform.delete]
    UI->>CQRS: dispatch('platform.delete', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/platform/delete/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:platform#deletePayment)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-platform-edit-v1"></a> platform.edit (`proc://clonerd.dev/cmd/platform/edit/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/platform/edit/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:platform#editAddress`  
> **Kontekst roboczy:** `BILLING` `MANAGER`  
> **Wymagane role:** `admin`, `billing`  
> **Powiązane widoki:** **Zespoły** ([`view=teams`](views/teams.md)), **Adres rozliczeniowy** ([`view=billing_address`](views/billing_address.md))  

**Opis działania:**  
Edycja danych bilingowych podmiotu / Edycja nazwy i budżetu zespołu

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (teams, billing_address)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [platform.edit]
    UI->>CQRS: dispatch('platform.edit', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/platform/edit/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:platform#editAddress)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-platform-open-v1"></a> platform.open (`proc://clonerd.dev/cmd/platform/open/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/platform/open/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:platform#openDetails`  
> **Kontekst roboczy:** `BILLING` `WORK`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Usługi i Aplikacje** ([`view=services`](views/services.md)), **Zamówienia** ([`view=orders`](views/orders.md))  

**Opis działania:**  
Podgląd szczegółów pozycji zamówienia / Szczegółowy podgląd parametrów i stanu integracji usługi

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (services, orders)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [platform.open]
    UI->>CQRS: dispatch('platform.open', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/platform/open/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:platform#openDetails)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-platform-status-v1"></a> platform.status-set (`proc://clonerd.dev/cmd/platform/status/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/platform/status/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:platform#setStatus`  
> **Kontekst roboczy:** `BILLING` `MANAGER`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Połączenia API** ([`view=connectors`](views/connectors.md)), **Faktury** ([`view=invoices`](views/invoices.md))  

**Opis działania:**  
Aktualizacja statusu księgowego faktury / Włączenie lub wyłączenie konektora API

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (connectors, invoices)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [platform.status-set]
    UI->>CQRS: dispatch('platform.status-set', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/platform/status/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:platform#setStatus)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-preferences-save-v1"></a> preferences.save (`proc://clonerd.dev/cmd/preferences/save/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/preferences/save/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:settings#savePrefs`  
> **Kontekst roboczy:** `CONFIG`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Ustawienia** ([`view=settings`](views/settings.md))  

**Opis działania:**  
Trwały zapis preferencji na koncie użytkownika

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (settings)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [preferences.save]
    UI->>CQRS: dispatch('preferences.save', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/preferences/save/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:settings#savePrefs)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-project-set-v1"></a> project.set (`proc://clonerd.dev/cmd/project/set/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/project/set/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:projects#set`  
> **Kontekst roboczy:** `WORK`  
> **Wymagane role:** `admin`, `team`  
> **Powiązane widoki:** **Moje nerdy (Digital Twins)** ([`view=accounts`](views/accounts.md))  

**Opis działania:**  
Przypisanie wybranego projektu do formularza nerda

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (accounts)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [project.set]
    UI->>CQRS: dispatch('project.set', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/project/set/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:projects#set)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-projects-fetch-v1"></a> projects.fetch (`proc://clonerd.dev/cmd/projects/fetch/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/projects/fetch/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:projects#fetch`  
> **Kontekst roboczy:** `WORK`  
> **Wymagane role:** `admin`, `team`  
> **Powiązane widoki:** **Moje nerdy (Digital Twins)** ([`view=accounts`](views/accounts.md))  

**Opis działania:**  
Pobranie listy projektów z podłączonych integracji API

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (accounts)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [projects.fetch]
    UI->>CQRS: dispatch('projects.fetch', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/projects/fetch/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:projects#fetch)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-pwa-install-v1"></a> pwa.install (`proc://clonerd.dev/cmd/pwa/install/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/pwa/install/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:platform#installPwa`  
> **Kontekst roboczy:** `CONFIG`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Pobierz aplikację** ([`view=downloads`](views/downloads.md))  

**Opis działania:**  
Monit instalacji aplikacji progresywnej (PWA) w systemie

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (downloads)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [pwa.install]
    UI->>CQRS: dispatch('pwa.install', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/pwa/install/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:platform#installPwa)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-record-delete-v1"></a> record.delete (`proc://clonerd.dev/cmd/record/delete/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/record/delete/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:collection#deleteRecord`  
> **Kontekst roboczy:** `WORK`  
> **Wymagane role:** `admin`, `team`  
> **Powiązane widoki:** **Moje nerdy (Digital Twins)** ([`view=accounts`](views/accounts.md))  

**Opis działania:**  
Przygotowanie planu usunięcia tożsamości nerda

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (accounts)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [record.delete]
    UI->>CQRS: dispatch('record.delete', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/record/delete/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:collection#deleteRecord)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-record-save-v1"></a> record.save (`proc://clonerd.dev/cmd/record/save/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/record/save/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:collection#saveRecord`  
> **Kontekst roboczy:** `WORK`  
> **Wymagane role:** `admin`, `team`  
> **Powiązane widoki:** **Moje nerdy (Digital Twins)** ([`view=accounts`](views/accounts.md))  

**Opis działania:**  
Przygotowanie planu zapisu konfiguracji nerda (IaC)

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (accounts)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [record.save]
    UI->>CQRS: dispatch('record.save', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/record/save/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:collection#saveRecord)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-replay-start-v1"></a> replay (`proc://clonerd.dev/cmd/replay/start/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/replay/start/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:diagnostics#startReplay`  
> **Kontekst roboczy:** `CONFIG`  
> **Wymagane role:** `admin`  
> **Powiązane widoki:** **Ślad i odtwarzanie** ([`view=diagnostics`](views/diagnostics.md))  

**Opis działania:**  
Załadowanie i odtworzenie śladu DSL w piaskownicy

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (diagnostics)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [replay]
    UI->>CQRS: dispatch('replay', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/replay/start/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:diagnostics#startReplay)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-service-ping-v1"></a> service.ping (`proc://clonerd.dev/cmd/service/ping/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/service/ping/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:platform#pingService`  
> **Kontekst roboczy:** `WORK`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Usługi i Aplikacje** ([`view=services`](views/services.md))  

**Opis działania:**  
Sprawdzenie dostępności usługi i pomiar opóźnienia w czasie rzeczywistym

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (services)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [service.ping]
    UI->>CQRS: dispatch('service.ping', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/service/ping/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:platform#pingService)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-sync-push-v1"></a> sync.push (`proc://clonerd.dev/cmd/sync/push/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/sync/push/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:sync#pushChanges`  
> **Kontekst roboczy:** `CONFIG`  
> **Wymagane role:** `admin`  
> **Powiązane widoki:** **Synchronizacja** ([`view=sync`](views/sync.md))  

**Opis działania:**  
Wymuszenie wysyłki lokalnych zmian do chmury

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (sync)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [sync.push]
    UI->>CQRS: dispatch('sync.push', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/sync/push/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:sync#pushChanges)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-sync-resolve-v1"></a> sync.resolve (`proc://clonerd.dev/cmd/sync/resolve/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/sync/resolve/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:sync#resolveConflict`  
> **Kontekst roboczy:** `CONFIG`  
> **Wymagane role:** `admin`  
> **Powiązane widoki:** **Synchronizacja** ([`view=sync`](views/sync.md))  

**Opis działania:**  
Wybór wersji rozstrzygnięcia konfliktu (Local vs Remote)

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (sync)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [sync.resolve]
    UI->>CQRS: dispatch('sync.resolve', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/sync/resolve/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:sync#resolveConflict)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-twin-heal-v1"></a> twin.heal (`proc://clonerd.dev/cmd/twin/heal/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/twin/heal/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:platform#healTwin`  
> **Kontekst roboczy:** `WORK`  
> **Wymagane role:** `admin`, `team`  
> **Powiązane widoki:** **Hosty i Maszyny** ([`view=hosts`](views/hosts.md))  

**Opis działania:**  
Autonomiczna naprawa geometrii okien EWMH i sesji X11

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (hosts)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [twin.heal]
    UI->>CQRS: dispatch('twin.heal', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/twin/heal/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:platform#healTwin)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-twin-open-v1"></a> twin.open (`proc://clonerd.dev/cmd/twin/open/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/twin/open/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:platform#openTwin`  
> **Kontekst roboczy:** `WORK`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Przegląd** ([`view=overview`](views/overview.md)), **Hosty i Maszyny** ([`view=hosts`](views/hosts.md))  

**Opis działania:**  
Otwarcie interaktywnego pulpitu noVNC i kontrolera Prepanel / Uruchomienie sesji zdalnego pulpitu noVNC na hoście docelowym

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (overview, hosts)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [twin.open]
    UI->>CQRS: dispatch('twin.open', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/twin/open/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:platform#openTwin)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-ui-layout-v1"></a> layout.set (`proc://clonerd.dev/cmd/ui/layout/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/ui/layout/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:navigation#setLayout`  
> **Kontekst roboczy:** `CONFIG`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Ustawienia** ([`view=settings`](views/settings.md))  

**Opis działania:**  
Wybór sposobu organizacji ekranu (desktop / onepage)

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (settings)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [layout.set]
    UI->>CQRS: dispatch('layout.set', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/ui/layout/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:navigation#setLayout)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-ui-mode-v1"></a> mode.set (`proc://clonerd.dev/cmd/ui/mode/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/ui/mode/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:navigation#setMode`  
> **Kontekst roboczy:** `MANAGER` `WORK`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Przegląd** ([`view=overview`](views/overview.md)), **Manager: Projekty i Tickety** ([`view=manager`](views/manager.md))  

**Opis działania:**  
Przełączenie trybu działania (user, demo, auto) / Uruchomienie autonomicznego trybu AUTO raportującego na tablicy

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (overview, manager)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [mode.set]
    UI->>CQRS: dispatch('mode.set', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/ui/mode/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:navigation#setMode)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-ui-theme-v1"></a> theme.set (`proc://clonerd.dev/cmd/ui/theme/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/ui/theme/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:navigation#setTheme`  
> **Kontekst roboczy:** `CONFIG`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Ustawienia** ([`view=settings`](views/settings.md))  

**Opis działania:**  
Natychmiastowa zmiana palety barw interfejsu

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (settings)
    participant CQRS as Dyspozytor CQRS
    participant Plan as Planfile Generator
    participant Runtime as Backend Runtime / DB
    participant Audit as Rejestr Audytu

    U->>UI: Wywołanie akcji [theme.set]
    UI->>CQRS: dispatch('theme.set', payload)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/ui/theme/v1
    CQRS->>Plan: Utwórz formalny plan zmiany (urn:clonerd:code:js:actions:navigation#setTheme)
    Plan-->>UI: Plan utworzony (awaiting_approval)
    U->>CQRS: plan.approve / plan.apply
    CQRS->>Runtime: Bezpieczne wykonanie w środowisku
    Runtime-->>Audit: Zapis operacji (audit_log)
    Runtime-->>UI: Potwierdzenie sukcesu (succeeded)
    UI-->>U: Aktualizacja stanu i powiadomienie (toast)

```

---

### <a id="proc-clonerd-dev-cmd-uri-open-v1"></a> uri.open (`proc://clonerd.dev/cmd/uri/open/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/uri/open/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:navigation#openURI`  
> **Kontekst roboczy:** `CONFIG`  
> **Wymagane role:** `admin`  
> **Powiązane widoki:** **Rejestr widoków** ([`view=registry`](views/registry.md))  

**Opis działania:**  
Rozwiązanie i uruchomienie widoku po kanonicznym URI

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (registry)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [uri.open]
    UI->>CQRS: dispatch('uri.open', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/uri/open/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:navigation#openURI)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---

### <a id="proc-clonerd-dev-cmd-view-open-v1"></a> view.open (`proc://clonerd.dev/cmd/view/open/v1`)

> **Procedura URI:** `proc://clonerd.dev/cmd/view/open/v1`  
> **Implementacja URN:** `urn:clonerd:code:js:actions:navigation#openView`  
> **Kontekst roboczy:** `BILLING` `WORK`  
> **Wymagane role:** `admin`, `billing`, `team`  
> **Powiązane widoki:** **Przegląd** ([`view=overview`](views/overview.md)), **Płatności i Rozliczenia** ([`view=billing`](views/billing.md))  

**Opis działania:**  
Przejście do modułów zamówień, faktur lub kart / Przejście do wybranego widoku z zachowaniem kontekstu

- **Formularz wejściowy:** _Brak powiązanego formularza_
- **Parametry:** _Brak dedykowanych parametrów url_

#### Diagram sekwencji realizacji procedury
```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs (overview, billing)
    participant CQRS as Dyspozytor CQRS
    participant Runtime as Backend Runtime / API

    U->>UI: Wywołanie operacji [view.open]
    UI->>CQRS: dispatch('view.open', query)
    Note over CQRS: Proces: proc://clonerd.dev/cmd/view/open/v1
    CQRS->>Runtime: Wywołanie procedury (urn:clonerd:code:js:actions:navigation#openView)
    Runtime-->>CQRS: Zwrócenie danych / stanu
    CQRS-->>UI: Re-render widoku i aktualizacja stanu
    UI-->>U: Prezentacja wyników

```

---


*Dokument wygenerowany automatycznie przez `docs/generate_view_docs.py` — weryfikowany w ramach `wellman check`.*
