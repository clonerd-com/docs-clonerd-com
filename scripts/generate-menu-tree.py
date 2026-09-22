#!/usr/bin/env python3
"""Build Unified API Registry and Dynamic Menu Tree for Clonerd Ecosystem.

Complies with wellmanifest/nl-api-llm standard:
- Schema: wellmanifest.api-registry/v1 and wellmanifest.menu-tree/v1
- Covers: clonerd-com/app, clonerd-com/premesh, paxlet-com/taskand, clonerd-com/prepanel
- Outputs: JSON and ES modules for frontend Command Palette and Chat integration
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

# Roots are derived from this script's location so the generator runs from any
# checkout, including a worktree; the environment overrides cover sibling
# repositories that a given deployment keeps elsewhere.
APP_ROOT = Path(os.environ.get("CLONERD_APP_ROOT") or Path(__file__).resolve().parents[1])
PREPANEL_ROOT = Path(os.environ.get("CLONERD_PREPANEL_ROOT") or APP_ROOT.parent / "prepanel")
NL_API_ROOT = Path(os.environ.get("CLONERD_NL_API_ROOT") or Path.home() / "github/wellmanifest/nl-api-llm")

if not NL_API_ROOT.is_dir():
    raise SystemExit(
        f"nl-api-llm standard not found at {NL_API_ROOT}. "
        "Set CLONERD_NL_API_ROOT to the checkout of wellmanifest/nl-api-llm."
    )

sys.path.insert(0, str(NL_API_ROOT))
from standard.nl_api_llm import (
    ApiEndpoint,
    ApiParameter,
    ApiRegistry,
    ApiService,
    InteractionType,
    MenuBinding,
    MenuGenerator,
    NLIntent,
    RestSpec,
)


def build_unified_registry() -> ApiRegistry:
    # 1. Services
    services = [
        ApiService(
            id="clonerd-app",
            name="Clonerd Control App API",
            protocol="rest",
            description="Lokalny i chmurowy serwer kontroli Clonerd (hosty, cyfrowe bliźniaki, fakturowanie, synchronizacja)",
            baseUrl="http://localhost:8891",
            defaultPort=8891,
        ),
        ApiService(
            id="premesh",
            name="Premesh Fleet & Mesh Runtime",
            protocol="rest",
            description="Niskopoziomowy silnik siatki P2P, inspekcja EWMH/X11, KVM input i forward portów",
            baseUrl="http://localhost:8081",
            defaultPort=8081,
        ),
        ApiService(
            id="taskand",
            name="Taskand Autonomous Execution Engine",
            protocol="rest",
            description="Silnik planowania DAG i asystent naprawy z modelem GLM-5.3 i biblioteką 38 procedur proc://",
            baseUrl="http://localhost:8077",
            defaultPort=8077,
        ),
        ApiService(
            id="prepanel",
            name="Prepanel Web Workspace",
            protocol="rest",
            description="Zunifikowany panel roboczy zintegrowany z noVNC, chatem agenta i scenariuszami C2004",
            baseUrl="http://localhost:8180",
            defaultPort=8180,
        ),
    ]

    # 2. Endpoints
    endpoints: list[ApiEndpoint] = [
        # --- Category: Flota i Hosty ---
        ApiEndpoint(
            id="app.hosts.list",
            service="clonerd-app",
            protocol="rest",
            title="Lista Hostów i Stanowisk",
            description="Pobiera listę wszystkich zarejestrowanych maszyn, stacji roboczych i węzłów floty.",
            readOnly=True,
            roles=["admin", "dev", "operator", "viewer"],
            tags=["hosts", "fleet", "inventory"],
            rest=RestSpec(method="GET", path="/v1/hosts"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["pokaż hosty", "wypisz maszyny", "lista stanowisk", "jakie mam hosty"]),
                NLIntent(lang="en", phrases=["list hosts", "show machines", "get workstations"]),
            ],
            menuBinding=MenuBinding(
                category="Flota i Hosty",
                group="Zarządzanie Węzłami",
                label="Lista maszyn i hostów",
                icon="server",
                order=10,
                viewRoute="hosts",
                interactionType=InteractionType.VIEW_NAVIGATE.value,
                badge="REST",
            ),
        ),
        ApiEndpoint(
            id="app.hosts.session",
            service="clonerd-app",
            protocol="rest",
            title="Otwórz Pulpit noVNC Hosta",
            description="Inicjalizuje i zwraca interaktywną sesję graficzną noVNC dla wybranego hosta.",
            readOnly=False,
            roles=["admin", "dev", "operator"],
            tags=["hosts", "novnc", "remote_desktop"],
            rest=RestSpec(method="POST", path="/v1/hosts/{host_id}/session"),
            parameters=[
                ApiParameter(name="host_id", type="string", location="path", required=True, default="nvidia", description="Identyfikator hosta (np. nvidia, minis, local)"),
            ],
            nlIntents=[
                NLIntent(lang="pl", phrases=["otwórz sesję novnc dla nvidia", "połącz z hostem nvidia", "uruchom pulpit zdalny"]),
                NLIntent(lang="en", phrases=["open novnc session for nvidia", "connect to host", "start remote desktop"]),
            ],
            menuBinding=MenuBinding(
                category="Flota i Hosty",
                group="Zarządzanie Węzłami",
                label="Pulpit zdalny noVNC",
                icon="monitor",
                order=20,
                interactionType=InteractionType.MODAL_FORM.value,
                badge="noVNC",
            ),
        ),
        ApiEndpoint(
            id="app.hosts.provision",
            service="clonerd-app",
            protocol="rest",
            title="Dodaj Nowego Hosta do Floty",
            description="Rejestruje nowy węzeł floty lub komputer PC w rejestrze urządzeń.",
            readOnly=False,
            roles=["admin", "dev"],
            tags=["hosts", "provision", "add"],
            rest=RestSpec(method="POST", path="/v1/hosts/provision"),
            parameters=[
                ApiParameter(name="name", type="string", location="body", required=True, description="Nazwa hosta (np. PC Nvidia Prototyp)"),
                ApiParameter(name="address", type="string", location="body", required=True, description="Adres IP lub DNS hosta"),
                ApiParameter(name="ssh_port", type="integer", location="body", required=False, default=22, description="Port SSH"),
            ],
            nlIntents=[
                NLIntent(lang="pl", phrases=["dodaj hosta", "zarejestruj nową maszynę", "podłącz stanowisko"]),
                NLIntent(lang="en", phrases=["provision host", "add machine", "register node"]),
            ],
            menuBinding=MenuBinding(
                category="Flota i Hosty",
                group="Zarządzanie Węzłami",
                label="Dodaj nowy host",
                icon="plus-circle",
                order=30,
                interactionType=InteractionType.MODAL_FORM.value,
                badge="Form",
            ),
        ),
        ApiEndpoint(
            id="prepanel.views.host_novnc",
            service="prepanel",
            protocol="rest",
            title="Pełny Pulpit noVNC (Prepanel)",
            description="Przejście do dedykowanego widoku pełnoekranowego pulpitu zdalnego w Prepanelu.",
            readOnly=True,
            roles=["admin", "dev", "operator", "viewer"],
            tags=["novnc", "prepanel", "screen"],
            rest=RestSpec(method="GET", path="/views/host-novnc"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["pokaż pełny pulpit novnc", "przejdź do host novnc"]),
                NLIntent(lang="en", phrases=["open full novnc desktop", "go to host novnc"]),
            ],
            menuBinding=MenuBinding(
                category="Flota i Hosty",
                group="Podgląd Graficzny",
                label="Pełny Pulpit noVNC",
                icon="maximize",
                order=40,
                viewRoute="/views/host-novnc?host=nvidia",
                interactionType=InteractionType.VIEW_NAVIGATE.value,
                badge="Prepanel",
            ),
        ),

        # --- Category: Pulpit, Okna i Siatka Premesh ---
        ApiEndpoint(
            id="app.processes.windows",
            service="clonerd-app",
            protocol="rest",
            title="Inspekcja Okien Pulpitu X11 / EWMH",
            description="Skanuje aktywne okna systemowe, pozycje i procesy robocze na wyświetlaczu X11.",
            readOnly=True,
            roles=["admin", "dev", "operator"],
            tags=["windows", "x11", "processes", "ewmh"],
            rest=RestSpec(method="GET", path="/v1/processes/windows"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["pokaż okna", "zbadaj aplikacje pulpitu", "jakie programy są otwarte"]),
                NLIntent(lang="en", phrases=["inspect windows", "show active apps", "list x11 windows"]),
            ],
            menuBinding=MenuBinding(
                category="Pulpit i Okna",
                group="Inspekcja X11",
                label="Inspekcja aktywnych okien",
                icon="layout",
                order=10,
                interactionType=InteractionType.TRIGGER.value,
                badge="X11",
            ),
        ),
        ApiEndpoint(
            id="app.stream.matrix",
            service="clonerd-app",
            protocol="rest",
            title="Dwukolumnowa Macierz Streamingu",
            description="Buduje macierz równoległego podglądu i strumieniowania okien między węzłami.",
            readOnly=True,
            roles=["admin", "dev", "operator"],
            tags=["stream", "matrix", "video"],
            rest=RestSpec(method="GET", path="/v1/stream/matrix"),
            parameters=[
                ApiParameter(name="source", type="string", location="query", required=False, default="local", description="Host źródłowy"),
                ApiParameter(name="target", type="string", location="query", required=False, default="nvidia", description="Host docelowy"),
            ],
            nlIntents=[
                NLIntent(lang="pl", phrases=["dwukolumnowy streaming procesów", "pokaż matrycę streamingu", "porównaj strumienie"]),
                NLIntent(lang="en", phrases=["stream matrix", "compare process streams", "dual column streaming"]),
            ],
            menuBinding=MenuBinding(
                category="Pulpit i Okna",
                group="Inspekcja X11",
                label="Dwukolumnowy streaming",
                icon="columns",
                order=20,
                interactionType=InteractionType.TRIGGER.value,
                badge="Stream",
            ),
        ),
        ApiEndpoint(
            id="premesh.ports.share",
            service="premesh",
            protocol="rest",
            title="Udostępnij Porty PC Nvidia do noVNC",
            description="Włącza reguły forwardowania portów 8100, 8096, 8094 z fizycznego PC do kontenera/pętli noVNC.",
            readOnly=False,
            roles=["admin", "dev"],
            tags=["ports", "premesh", "sharing", "networking"],
            rest=RestSpec(method="POST", path="/api/mesh/ports/share"),
            parameters=[
                ApiParameter(name="host", type="string", location="body", required=True, default="nvidia", description="Nazwa węzła źródłowego"),
                ApiParameter(name="ports", type="array", location="body", required=True, default=[8100, 8096, 8094], description="Lista portów TCP do forwardowania"),
            ],
            nlIntents=[
                NLIntent(lang="pl", phrases=["udostępnij porty", "odblokuj porty 8100 8096 do novnc", "przekieruj porty z pc nvidia"]),
                NLIntent(lang="en", phrases=["share ports", "forward ports to novnc", "expose pc ports"]),
            ],
            menuBinding=MenuBinding(
                category="Pulpit i Okna",
                group="Siatka Premesh",
                label="Udostępnij porty do noVNC",
                icon="share-2",
                order=30,
                interactionType=InteractionType.MODAL_FORM.value,
                badge="Net",
            ),
        ),
        ApiEndpoint(
            id="premesh.logs.fetch",
            service="premesh",
            protocol="rest",
            title="Dziennik Zdarzeń Premesh",
            description="Pobiera ustrukturyzowane logi systemowe i diagnostyczne z demonów sieciowych i KVM.",
            readOnly=True,
            roles=["admin", "dev"],
            tags=["logs", "diagnostics", "journald"],
            rest=RestSpec(method="GET", path="/api/mesh/logs"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["pokaż logi premesh", "pobierz logi systemowe", "dziennik zdarzeń"]),
                NLIntent(lang="en", phrases=["get premesh logs", "fetch system logs", "show audit logs"]),
            ],
            menuBinding=MenuBinding(
                category="Pulpit i Okna",
                group="Siatka Premesh",
                label="Logi systemowe Premesh",
                icon="file-text",
                order=40,
                interactionType=InteractionType.TRIGGER.value,
                badge="Logs",
            ),
        ),

        # --- Category: Zadania i Planowanie Taskand ---
        ApiEndpoint(
            id="taskand.doctor",
            service="taskand",
            protocol="rest",
            title="Lekarz Taskand (Samodiagnostyka i Audyt)",
            description="Uruchamia procedurę diagnostyczną [doctor], audytując stan węzłów, modeli LLM i procesów roboczych.",
            readOnly=True,
            roles=["admin", "dev", "operator"],
            tags=["taskand", "doctor", "diagnostics", "glm53"],
            rest=RestSpec(method="POST", path="/api/taskand/chat"),
            parameters=[
                ApiParameter(name="prompt", type="string", location="body", required=True, default="[doctor]", description="Komenda diagnostyczna dla asystenta Taskand"),
            ],
            nlIntents=[
                NLIntent(lang="pl", phrases=["lekarz taskand", "doktor taskand", "sprawdź stan taskand", "audyt procesów"]),
                NLIntent(lang="en", phrases=["taskand doctor", "diagnose taskand", "audit processes"]),
            ],
            menuBinding=MenuBinding(
                category="Zadania Taskand",
                group="Silnik Autonomiczny",
                label="Lekarz Taskand [doctor]",
                icon="activity",
                order=10,
                interactionType=InteractionType.TRIGGER.value,
                badge="GLM-5.3",
            ),
        ),
        ApiEndpoint(
            id="taskand.plan",
            service="taskand",
            protocol="rest",
            title="Dekompozycja Zadania na Graf DAG",
            description="Kompiluje instrukcję języka naturalnego na hierarchiczny graf DAG zadań procedury proc://taskand.dev.",
            readOnly=False,
            roles=["admin", "dev"],
            tags=["taskand", "plan", "dag", "workflow"],
            rest=RestSpec(method="POST", path="/api/kvm/taskand/plan"),
            parameters=[
                ApiParameter(name="task", type="string", location="body", required=True, description="Treść zadania do zaplanowania (np. 'Zbuduj środowisko testowe i uruchom test HUI')"),
            ],
            nlIntents=[
                NLIntent(lang="pl", phrases=["zaplanuj zadanie w taskand", "utwórz plan dag", "dekomponuj workflow"]),
                NLIntent(lang="en", phrases=["plan task in taskand", "create dag plan", "decompose workflow"]),
            ],
            menuBinding=MenuBinding(
                category="Zadania Taskand",
                group="Silnik Autonomiczny",
                label="Planowanie grafu DAG",
                icon="git-merge",
                order=20,
                interactionType=InteractionType.MODAL_FORM.value,
                badge="DAG",
            ),
        ),
        ApiEndpoint(
            id="taskand.processes",
            service="taskand",
            protocol="rest",
            title="Katalog 38 Procesów Taskand",
            description="Zwraca spis wszystkich 38 zarejestrowanych procedur wykonawczych proc://taskand.dev/*.",
            readOnly=True,
            roles=["admin", "dev", "operator", "viewer"],
            tags=["taskand", "processes", "catalog"],
            rest=RestSpec(method="GET", path="/api/kvm/taskand/processes"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["pokaż procesy taskand", "lista procedur taskand", "katalog proc"]),
                NLIntent(lang="en", phrases=["list taskand processes", "show proc catalog"]),
            ],
            menuBinding=MenuBinding(
                category="Zadania Taskand",
                group="Silnik Autonomiczny",
                label="Katalog procesów (38)",
                icon="cpu",
                order=30,
                interactionType=InteractionType.TRIGGER.value,
                badge="38 Proc",
            ),
        ),

        # --- Category: KVM & Automatyzacja Scenariuszy ---
        ApiEndpoint(
            id="prepanel.views.chat",
            service="prepanel",
            protocol="rest",
            title="Chat LLM & noVNC (Prepanel)",
            description="Interaktywny widok dzielony: Asystent LLM + Podgląd pulpitu noVNC + Konsola poleceń.",
            readOnly=True,
            roles=["admin", "dev", "operator", "viewer"],
            tags=["chat", "novnc", "prepanel", "llm"],
            rest=RestSpec(method="GET", path="/views/chat"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["otwórz chat prepanel", "przejdź do czatu z podglądem novnc"]),
                NLIntent(lang="en", phrases=["open prepanel chat", "go to chat novnc view"]),
            ],
            menuBinding=MenuBinding(
                category="Scenariusze i KVM",
                group="Interakcja C2004",
                label="Chat LLM & noVNC",
                icon="message-square",
                order=10,
                viewRoute="/views/chat?host=nvidia&account=prototypowanie&novnc=loopback&port=6084",
                interactionType=InteractionType.VIEW_NAVIGATE.value,
                badge="Główny",
            ),
        ),
        ApiEndpoint(
            id="prepanel.scenarios.test_hui",
            service="prepanel",
            protocol="rest",
            title="Uruchom Test Manualny HUI C2004",
            description="Wykonuje automatyczny scenariusz nawigacji i weryfikacji okna Test HUI w sesji noVNC.",
            readOnly=False,
            roles=["admin", "dev", "operator"],
            tags=["scenarios", "hui", "c2004", "kvm"],
            rest=RestSpec(method="POST", path="/api/scenarios/test_hui"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["uruchom test hui", "wykonaj test manualny hui", "scenariusz hui"]),
                NLIntent(lang="en", phrases=["run test hui", "execute hui manual test"]),
            ],
            menuBinding=MenuBinding(
                category="Scenariusze i KVM",
                group="Interakcja C2004",
                label="Uruchom Test HUI C2004",
                icon="play-circle",
                order=20,
                interactionType=InteractionType.TRIGGER.value,
                badge="C2004",
            ),
        ),
        ApiEndpoint(
            id="prepanel.scenarios.connect_scenario",
            service="prepanel",
            protocol="rest",
            title="Edytor Connect-Scenario C2004",
            description="Nawigacja do scenariusza łączenia i konfiguracji w sesji noVNC.",
            readOnly=False,
            roles=["admin", "dev", "operator"],
            tags=["scenarios", "connect", "c2004"],
            rest=RestSpec(method="POST", path="/api/scenarios/connect_scenario"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["uruchom connect scenario", "nawiguj do connect scenario"]),
                NLIntent(lang="en", phrases=["run connect scenario", "open connect scenario"]),
            ],
            menuBinding=MenuBinding(
                category="Scenariusze i KVM",
                group="Interakcja C2004",
                label="Edytor Connect-Scenario",
                icon="terminal",
                order=30,
                interactionType=InteractionType.TRIGGER.value,
                badge="C2004",
            ),
        ),
        ApiEndpoint(
            id="premesh.kvm.screenshot",
            service="premesh",
            protocol="rest",
            title="Zrzut Ekranu Pulpitu X11",
            description="Pobiera natychmiastowy zrzut ekranu aktywnej sesji X11/noVNC.",
            readOnly=True,
            roles=["admin", "dev", "operator"],
            tags=["screenshot", "kvm", "capture"],
            rest=RestSpec(method="GET", path="/api/kvm/screenshot"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["zrób zrzut ekranu", "screenshot pulpitu", "pokaż ekran"]),
                NLIntent(lang="en", phrases=["take screenshot", "capture desktop screen"]),
            ],
            menuBinding=MenuBinding(
                category="Scenariusze i KVM",
                group="Operacje KVM",
                label="Zrzut ekranu pulpitu",
                icon="camera",
                order=40,
                interactionType=InteractionType.TRIGGER.value,
                badge="KVM",
            ),
        ),

        # --- Category: Płatności i Rozliczenia ---
        ApiEndpoint(
            id="app.billing.checkout",
            service="clonerd-app",
            protocol="rest",
            title="Utwórz Zamówienie i Płatność",
            description="Inicjalizuje sesję płatności subskrypcyjnej (Przelewy24, PayPal) dla planów Basic, Pro, Max.",
            readOnly=False,
            roles=["admin", "operator", "viewer"],
            tags=["billing", "checkout", "p24", "paypal"],
            rest=RestSpec(method="POST", path="/v1/pay/checkout"),
            parameters=[
                ApiParameter(name="plan", type="string", location="body", required=True, default="pro", enum=["basic", "pro", "max"], description="Wybrany plan abonamentowy"),
                ApiParameter(name="provider", type="string", location="body", required=True, default="przelewy24", enum=["przelewy24", "paypal"], description="Bramka płatnicza"),
            ],
            nlIntents=[
                NLIntent(lang="pl", phrases=["kup plan pro", "zamów subskrypcję przez p24", "opłać plan max paypal"]),
                NLIntent(lang="en", phrases=["buy pro plan", "checkout via paypal", "order subscription"]),
            ],
            menuBinding=MenuBinding(
                category="Płatności i Kasa",
                group="Kasa i Subskrypcje",
                label="Kasa (P24 / PayPal)",
                icon="credit-card",
                order=10,
                interactionType=InteractionType.MODAL_FORM.value,
                badge="P24",
            ),
        ),
        ApiEndpoint(
            id="app.billing.invoice_create",
            service="clonerd-app",
            protocol="rest",
            title="Wystaw Fakturę VAT (wFirma / KSeF)",
            description="Generuje fakturę VAT B2B przez zintegrowany system wFirma z automatyczną rejestracją KSeF.",
            readOnly=False,
            roles=["admin", "operator"],
            tags=["billing", "invoice", "wfirma", "ksef"],
            rest=RestSpec(method="POST", path="/v1/pay/invoices/create"),
            parameters=[
                ApiParameter(name="name", type="string", location="body", required=True, description="Nazwa kontrahenta / firmy"),
                ApiParameter(name="tax_id", type="string", location="body", required=False, description="NIP / Tax ID kontrahenta"),
                ApiParameter(name="amount", type="number", location="body", required=True, default=149.0, description="Kwota netto faktury"),
                ApiParameter(name="currency", type="string", location="body", required=False, default="PLN", enum=["PLN", "EUR", "USD", "GBP"], description="Waluta dokumentu"),
            ],
            nlIntents=[
                NLIntent(lang="pl", phrases=["wystaw fakturę", "faktura dla firmy", "utwórz fakturę vat"]),
                NLIntent(lang="en", phrases=["create invoice", "issue vat invoice", "wfirma invoice"]),
            ],
            menuBinding=MenuBinding(
                category="Płatności i Kasa",
                group="Faktury i Księgowość",
                label="Wystaw fakturę (wFirma)",
                icon="file-plus",
                order=20,
                interactionType=InteractionType.MODAL_FORM.value,
                badge="wFirma",
            ),
        ),
        ApiEndpoint(
            id="app.billing.invoices_list",
            service="clonerd-app",
            protocol="rest",
            title="Historia Faktur i Płatności",
            description="Przeglądanie listy wystawionych faktur, statusów opłacenia oraz linków do pobrania PDF.",
            readOnly=True,
            roles=["admin", "operator", "viewer"],
            tags=["billing", "invoices", "list"],
            rest=RestSpec(method="GET", path="/v1/pay/invoices"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["pokaż faktury", "lista faktur", "historia rozliczeń"]),
                NLIntent(lang="en", phrases=["list invoices", "show billing history"]),
            ],
            menuBinding=MenuBinding(
                category="Płatności i Kasa",
                group="Faktury i Księgowość",
                label="Lista faktur",
                icon="file-text",
                order=30,
                viewRoute="billing",
                interactionType=InteractionType.VIEW_NAVIGATE.value,
                badge="Billing",
            ),
        ),

        # --- Category: Dane, Rekordy i Tożsamość ---
        ApiEndpoint(
            id="app.records.list",
            service="clonerd-app",
            protocol="rest",
            title="Przegląd Rekordów Konfiguracji",
            description="Odczytuje ustrukturyzowane rekordy encji systemowych (profile, usługi, narzędzia, zespoły).",
            readOnly=True,
            roles=["admin", "dev", "operator", "viewer"],
            tags=["records", "data", "entities"],
            rest=RestSpec(method="GET", path="/api/records"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["pokaż rekordy", "lista konfiguracji", "przegląd danych"]),
                NLIntent(lang="en", phrases=["list records", "show entities"]),
            ],
            menuBinding=MenuBinding(
                category="Dane i Tożsamość",
                group="Encje Systemu",
                label="Rekordy i konfiguracja",
                icon="database",
                order=10,
                viewRoute="overview",
                interactionType=InteractionType.VIEW_NAVIGATE.value,
                badge="DB",
            ),
        ),
        ApiEndpoint(
            id="app.sync.run",
            service="clonerd-app",
            protocol="rest",
            title="Wymuś Synchronizację Teraz",
            description="Wyzwalacz natychmiastowej synchronizacji danych między lokalną bazą a chmurą.",
            readOnly=False,
            roles=["admin", "dev", "operator"],
            tags=["sync", "replication", "cloud"],
            rest=RestSpec(method="POST", path="/api/sync/run"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["synchronizacja", "synchronizuj teraz", "wymuś synchronizację"]),
                NLIntent(lang="en", phrases=["sync now", "force synchronization", "run replication"]),
            ],
            menuBinding=MenuBinding(
                category="Dane i Tożsamość",
                group="Synchronizacja Mesh",
                label="Wymuś synchronizację",
                icon="refresh-cw",
                order=20,
                interactionType=InteractionType.TRIGGER.value,
                badge="Sync",
            ),
        ),
        ApiEndpoint(
            id="app.sync.status",
            service="clonerd-app",
            protocol="rest",
            title="Status Synchronizacji Rozproszonej",
            description="Sprawdza stan kolejki zmian, konfliktów i replikacji z instancją centralną.",
            readOnly=True,
            roles=["admin", "dev", "operator", "viewer"],
            tags=["sync", "status"],
            rest=RestSpec(method="GET", path="/api/sync/status"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["status synchronizacji", "stan replikacji", "czy zsynchronizowane"]),
                NLIntent(lang="en", phrases=["sync status", "check replication state"]),
            ],
            menuBinding=MenuBinding(
                category="Dane i Tożsamość",
                group="Synchronizacja Mesh",
                label="Status synchronizacji",
                icon="activity",
                order=30,
                viewRoute="sync",
                interactionType=InteractionType.VIEW_NAVIGATE.value,
                badge="Status",
            ),
        ),
        ApiEndpoint(
            id="app.platform.status",
            service="clonerd-app",
            protocol="rest",
            title="Stan Platformy i Telemetria",
            description="Globalny stan zdrowia komponentów, bazy danych, pamięci podręcznej i zarejestrowanych usług.",
            readOnly=True,
            roles=["admin", "dev", "operator", "viewer"],
            tags=["status", "health", "telemetry"],
            rest=RestSpec(method="GET", path="/status.json"),
            nlIntents=[
                NLIntent(lang="pl", phrases=["status platformy", "stan systemu", "zdrowie aplikacji", "ping"]),
                NLIntent(lang="en", phrases=["system status", "health check", "platform ping"]),
            ],
            menuBinding=MenuBinding(
                category="Dane i Tożsamość",
                group="Telemetria",
                label="Stan zdrowia platformy",
                icon="check-circle",
                order=40,
                interactionType=InteractionType.TRIGGER.value,
                badge="Health",
            ),
        ),
    ]

    return ApiRegistry(
        schema="wellmanifest.api-registry/v1",
        version="1.0.0",
        services=services,
        endpoints=endpoints,
        metadata={
            "generator": "clonerd-com/app/scripts/generate-menu-tree.py",
            "standard": "wellmanifest/nl-api-llm",
            "totalEndpoints": len(endpoints),
            "servicesCount": len(services),
        },
    )


def main():
    print("Budowanie ujednoliconego rejestru API i drzewa menu dla ekosystemu Clonerd...")
    registry = build_unified_registry()
    generator = MenuGenerator(registry)
    menu_tree = generator.generate_menu(user_role="admin")

    # Destination paths
    contracts_dir = APP_ROOT / "contracts/menu"
    contracts_dir.mkdir(parents=True, exist_ok=True)
    
    web_gen_dir = APP_ROOT / "web/core/generated"
    web_gen_dir.mkdir(parents=True, exist_ok=True)

    prepanel_views_dir = PREPANEL_ROOT / "src/prepanel/views"
    prepanel_views_dir.mkdir(parents=True, exist_ok=True)

    # 1. Write Registry JSON
    reg_json_path = contracts_dir / "api-registry.v1.json"
    reg_json_path.write_text(json.dumps(registry.to_dict(), indent=2, ensure_ascii=False) + "\n")
    print(f"✓ Zapisano rejestr API: {reg_json_path} ({len(registry.endpoints)} endpointów)")

    # 2. Write Menu Tree JSON in contracts
    menu_json_path = contracts_dir / "menu-tree.v1.json"
    menu_json_path.write_text(json.dumps(menu_tree, indent=2, ensure_ascii=False) + "\n")
    print(f"✓ Zapisano kontrakt menu: {menu_json_path}")

    # 3. Write Menu Tree JSON in web/core/generated
    web_menu_json = web_gen_dir / "menu-tree.json"
    web_menu_json.write_text(json.dumps(menu_tree, indent=2, ensure_ascii=False) + "\n")
    print(f"✓ Zapisano menu JSON dla frontendu: {web_menu_json}")

    # 4. Write Menu Tree JS ES Module
    web_menu_js = web_gen_dir / "menu-tree.js"
    js_content = f"""// Generated by scripts/generate-menu-tree.py (wellmanifest/nl-api-llm)
export const menuTree = {json.dumps(menu_tree, indent=2, ensure_ascii=False)};
export default menuTree;
"""
    web_menu_js.write_text(js_content)
    print(f"✓ Zapisano moduł JS menu: {web_menu_js}")

    # 5. Write Menu Tree JSON for Prepanel
    prepanel_menu_json = prepanel_views_dir / "menu-tree.json"
    prepanel_menu_json.write_text(json.dumps(menu_tree, indent=2, ensure_ascii=False) + "\n")
    print(f"✓ Zapisano kopię menu dla Prepanel: {prepanel_menu_json}")

    print("\nSUKCES: Drzewo menu wygenerowane pomyślnie.")
    print(f" - Kategorie: {len(menu_tree.get('categories', []))}")
    print(f" - Elementy w indeksie wyszukiwania: {len(menu_tree.get('searchIndex', []))}")


if __name__ == "__main__":
    main()
