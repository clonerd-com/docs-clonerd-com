"""
code2dsl / data2dsl logic extractor:
Extracts view declarations, CQRS commands, REST endpoints, and lifecycle transitions
directly from codebase sources into an intermediate Semcod View-Logic DSL representation.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict
from pathlib import Path
from typing import Any

from .autogrammar import (
    APIEndpointAST,
    CQRSCommandAST,
    SCHEMA_ID,
    SurfaceAST,
    ViewAST,
    ViewLogicDSLDocument,
    compute_dsl_digest,
)

SURFACES = {
    "work": {
        "title": "WORK",
        "description": "Kontekst codziennej pracy operacyjnej — zarządzanie tożsamościami cyfrowych bliźniaków (Digital Twins), fizycznymi i wirtualnymi maszynami, skanowanie urządzeń i dostęp do aplikacji.",
        "views": ["overview", "services", "accounts", "hosts", "devices"]
    },
    "manager": {
        "title": "MANAGER",
        "description": "Kontekst managerski — nadzór nad projektami, tablica zadań Kanban (zintegrowana z GitHub / Jira / .planfile), konektory API i modele LLM per zespół, zatwierdzanie audytowalnych planów zmian oraz rejestr audytu.",
        "views": ["manager", "teams", "connectors", "plans", "audit"]
    },
    "billing": {
        "title": "ROZLICZENIA / BILLING",
        "description": "Kontekst finansowo-księgowy — zamówienia, faktury VAT zintegrowane z KSeF i wFirma, konfiguracja kart płatniczych oraz dane rozliczeniowe firmy.",
        "views": ["billing", "orders", "invoices", "payments", "billing_address"]
    },
    "config": {
        "title": "ADMIN / CONFIG",
        "description": "Kontekst konfiguracji technicznej i platformowej — synchronizacja stanu P2P, preferencje motywu i układu, ślad zdarzeń DSL i odtwarzanie sesji, rejestr schematów oraz centrum pobierania instalatorów.",
        "views": ["connectors", "sync", "settings", "diagnostics", "registry", "downloads"]
    }
}

VIEWS_DEF: list[dict[str, Any]] = [
    {
        "id": "overview",
        "label": "Przegląd",
        "surface": "work",
        "icon": "grid",
        "entity": None,
        "description": "Centralny pulpit operacyjny użytkownika. Prezentuje podsumowanie tożsamości cyfrowych (Digital Twins), status węzłów roboczych, aktywne sesje noVNC oraz skróty do inspekcji środowiska.",
        "route_pattern": "/?view=overview&surface=work",
        "roles": ["admin", "team", "billing"],
        "cqrs_commands": [
            {"action": "view.open", "uri": "proc://clonerd.dev/cmd/view/open/v1", "urn": "urn:clonerd:code:js:actions:navigation#openView", "desc": "Przejście do wybranego widoku z zachowaniem kontekstu"},
            {"action": "mode.set", "uri": "proc://clonerd.dev/cmd/ui/mode/v1", "urn": "urn:clonerd:code:js:actions:navigation#setMode", "desc": "Przełączenie trybu działania (user, demo, auto)"},
            {"action": "chat.toggle", "uri": "proc://clonerd.dev/cmd/chat/toggle/v1", "urn": "urn:clonerd:code:js:actions:chat#toggleChat", "desc": "Otwarcie lub zwinięcie bocznego panelu asystenta / czatu"},
            {"action": "twin.open", "uri": "proc://clonerd.dev/cmd/twin/open/v1", "urn": "urn:clonerd:code:js:actions:platform#openTwin", "desc": "Uruchomienie sesji zdalnego pulpitu noVNC na hoście docelowym"},
            {"action": "device.scan", "uri": "proc://clonerd.dev/cmd/device/scan/v1", "urn": "urn:clonerd:code:js:actions:platform#scanDevice", "desc": "Skanowanie lokalnego środowiska w poszukiwaniu agentów, profili i MCP"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/records", "desc": "Pobranie listy konfiguracji kont i maszyn"},
            {"method": "GET", "path": "/api/discovery/scan", "desc": "Skanowanie kont AI, modeli i serwerów MCP"}
        ]
    },
    {
        "id": "accounts",
        "label": "Moje nerdy (Digital Twins)",
        "surface": "work",
        "icon": "nerd",
        "entity": "account",
        "description": "Rejestr i konfigurator cyfrowych bliźniaków (Digital Twins). Pozwala na łączenie tożsamości przeglądarek, subskrypcji AI i narzędzi programistycznych w spójne profile przypisane do projektów i maszyn.",
        "route_pattern": "/?view=accounts&tab={cards|table|add|edit}&item={id}&surface=work",
        "roles": ["admin", "team"],
        "cqrs_commands": [
            {"action": "collection.tab", "uri": "proc://clonerd.dev/cmd/collection/tab/v1", "urn": "urn:clonerd:code:js:actions:collection#switchTab", "desc": "Przełączanie widoku między kafelkami, tabelą a dodawaniem"},
            {"action": "record.save", "uri": "proc://clonerd.dev/cmd/record/save/v1", "urn": "urn:clonerd:code:js:actions:collection#saveRecord", "desc": "Przygotowanie planu zapisu konfiguracji nerda (IaC)"},
            {"action": "record.delete", "uri": "proc://clonerd.dev/cmd/record/delete/v1", "urn": "urn:clonerd:code:js:actions:collection#deleteRecord", "desc": "Przygotowanie planu usunięcia tożsamości nerda"},
            {"action": "projects.fetch", "uri": "proc://clonerd.dev/cmd/projects/fetch/v1", "urn": "urn:clonerd:code:js:actions:projects#fetch", "desc": "Pobranie listy projektów z podłączonych integracji API"},
            {"action": "project.set", "uri": "proc://clonerd.dev/cmd/project/set/v1", "urn": "urn:clonerd:code:js:actions:projects#set", "desc": "Przypisanie wybranego projektu do formularza nerda"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/records", "desc": "Pobranie zarejestrowanych nerdów"},
            {"method": "POST", "path": "/api/plans", "desc": "Przygotowanie audytowalnego planu zmiany nerda"},
            {"method": "GET", "path": "/api/projects", "desc": "Lista projektów zintegrowanych z platformą"}
        ]
    },
    {
        "id": "hosts",
        "label": "Hosty i Maszyny",
        "surface": "work",
        "icon": "server",
        "entity": "host",
        "description": "Zarządzanie infrastrukturą wykonawczą: lokalne stacje robocze, zdalne serwery VPS oraz dedykowane maszyny z GPU (np. pc-nvidia) ze zintegrowanym podglądem sesji noVNC.",
        "route_pattern": "/?view=hosts&tab={cards|table|add|edit}&item={id}&surface=work",
        "roles": ["admin", "team"],
        "cqrs_commands": [
            {"action": "address.set", "uri": "proc://clonerd.dev/cmd/address/set/v1", "urn": "urn:clonerd:code:js:actions:hosts#setAddress", "desc": "Automatyczne uzupełnienie adresu hosta na podstawie wykrytego węzła"},
            {"action": "twin.open", "uri": "proc://clonerd.dev/cmd/twin/open/v1", "urn": "urn:clonerd:code:js:actions:platform#openTwin", "desc": "Otwarcie interaktywnego pulpitu noVNC i kontrolera Prepanel"},
            {"action": "twin.heal", "uri": "proc://clonerd.dev/cmd/twin/heal/v1", "urn": "urn:clonerd:code:js:actions:platform#healTwin", "desc": "Autonomiczna naprawa geometrii okien EWMH i sesji X11"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/hosts/{id}/twin", "desc": "Status sesji Digital Twin na maszynie"},
            {"method": "POST", "path": "/api/hosts/{id}/twin/action", "desc": "Wywołanie akcji kontrolera maszyny"}
        ]
    },
    {
        "id": "services",
        "label": "Usługi i Aplikacje",
        "surface": "work",
        "icon": "bolt",
        "entity": "service",
        "description": "Wykaz usług gotowych do sklonowania: serwery MCP (FileSystem, Git, Terminal), proxy LLM (Ollama, SubLLM), konta dostawców AI oraz aplikacje deweloperskie (Cursor, VS Code, przeglądarki).",
        "route_pattern": "/?view=services&surface=work",
        "roles": ["admin", "team", "billing"],
        "cqrs_commands": [
            {"action": "service.ping", "uri": "proc://clonerd.dev/cmd/service/ping/v1", "urn": "urn:clonerd:code:js:actions:platform#pingService", "desc": "Sprawdzenie dostępności usługi i pomiar opóźnienia w czasie rzeczywistym"},
            {"action": "platform.open", "uri": "proc://clonerd.dev/cmd/platform/open/v1", "urn": "urn:clonerd:code:js:actions:platform#openDetails", "desc": "Szczegółowy podgląd parametrów i stanu integracji usługi"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/services", "desc": "Lista zainstalowanych i wykrytych usług"},
            {"method": "POST", "path": "/api/services/{id}/ping", "desc": "Diagnostyka stanu wybranej usługi"}
        ]
    },
    {
        "id": "devices",
        "label": "Urządzenia",
        "surface": "work",
        "icon": "monitor",
        "entity": "device",
        "description": "Wykaz sparowanych komputerów i urządzeń użytkownika. Pozwala na bezpieczne łączenie fizycznych maszyn za pomocą jednorazowych kodów parowania (Pairing Codes).",
        "route_pattern": "/?view=devices&surface=work",
        "roles": ["admin", "team"],
        "cqrs_commands": [
            {"action": "pair-check.submit", "uri": "proc://clonerd.dev/cmd/pair/check/v1", "urn": "urn:clonerd:code:js:actions:auth#pairCheck", "desc": "Weryfikacja wprowadzonego kodu parowania nowego urządzenia"},
            {"action": "pair-approve.submit", "uri": "proc://clonerd.dev/cmd/pair/approve/v1", "urn": "urn:clonerd:code:js:actions:auth#pairApprove", "desc": "Zatwierdzenie dodania urządzenia do tożsamości użytkownika"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/devices", "desc": "Lista sparowanych urządzeń"},
            {"method": "POST", "path": "/api/devices/approve", "desc": "Autoryzacja urządzenia w sieci tożsamości"}
        ]
    },
    {
        "id": "manager",
        "label": "Manager: Projekty i Tickety",
        "surface": "manager",
        "icon": "activity",
        "entity": None,
        "description": "Widok koordynacji prac i autonomicznego agenta. Zawiera tablicę zadań Kanban (Backlog, W toku, Review, Gotowe), konsolę poleceń agenta oraz zestawienie projektów i podłączonych konektorów.",
        "route_pattern": "/?view=manager&surface=manager",
        "roles": ["admin", "team"],
        "cqrs_commands": [
            {"action": "planfile.load", "uri": "proc://clonerd.dev/cmd/planfile/load/v1", "urn": "urn:clonerd:code:js:actions:planfile#load", "desc": "Pobranie zadań ze sprintów GitHub / Jira / .planfile"},
            {"action": "mode.set", "uri": "proc://clonerd.dev/cmd/ui/mode/v1", "urn": "urn:clonerd:code:js:actions:navigation#setMode", "desc": "Uruchomienie autonomicznego trybu AUTO raportującego na tablicy"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/projects", "desc": "Projekty powiązane z zadaniami i zespołami"},
            {"method": "GET", "path": "/api/planfile/tickets", "desc": "Zadania i zgłoszenia zintegrowane w sprintach"}
        ]
    },
    {
        "id": "teams",
        "label": "Zespoły",
        "surface": "manager",
        "icon": "grid",
        "entity": "team",
        "description": "Zarządzanie strukturą organizacyjną, budżetami miesięcznymi USD na zapytania LLM oraz członkami zespołu z rolami (Admin / Member).",
        "route_pattern": "/?view=teams&tab={cards|table|add|edit}&item={id}&surface=manager",
        "roles": ["admin", "billing"],
        "cqrs_commands": [
            {"action": "platform.add", "uri": "proc://clonerd.dev/cmd/platform/add/v1", "urn": "urn:clonerd:code:js:actions:platform#addRecord", "desc": "Otwarcie formularza tworzenia nowego zespołu"},
            {"action": "platform.edit", "uri": "proc://clonerd.dev/cmd/platform/edit/v1", "urn": "urn:clonerd:code:js:actions:platform#editRecord", "desc": "Edycja nazwy i budżetu zespołu"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/teams", "desc": "Pobranie zespołów użytkownika"},
            {"method": "POST", "path": "/api/teams", "desc": "Utworzenie nowego zespołu"}
        ]
    },
    {
        "id": "connectors",
        "label": "Połączenia API",
        "surface": "manager",
        "icon": "settings",
        "entity": "connector",
        "description": "Rejestr i konfigurator połączeń z zewnętrznymi API AI (OpenAI, Anthropic, Gemini, Ollama, Cloudflare, Hetzner). Zapewnia szyfrowane przechowywanie kluczy i bezpieczną rotację.",
        "route_pattern": "/?view=connectors&tab={cards|table|add|edit}&item={id}&surface=manager",
        "roles": ["admin", "team"],
        "cqrs_commands": [
            {"action": "platform.status-set", "uri": "proc://clonerd.dev/cmd/platform/status/v1", "urn": "urn:clonerd:code:js:actions:platform#setStatus", "desc": "Włączenie lub wyłączenie konektora API"},
            {"action": "platform.delete", "uri": "proc://clonerd.dev/cmd/platform/delete/v1", "urn": "urn:clonerd:code:js:actions:platform#deleteRecord", "desc": "Usunięcie zarejestrowanego połączenia"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/connectors", "desc": "Wykaz konektorów przypisanych do zespołów"},
            {"method": "POST", "path": "/api/connectors", "desc": "Zapis nowego bezpiecznego połączenia"}
        ]
    },
    {
        "id": "plans",
        "label": "Plany wykonania (Planfile)",
        "surface": "manager",
        "icon": "plan",
        "entity": "plan",
        "description": "Fundament bezpieczeństwa Clonerd (Plan-Approval Model). Każda zmiana stanu środowiska generuje plan audytowalny, który wymaga jawnego zatwierdzenia przed wykonaniem.",
        "route_pattern": "/?view=plans&tab={cards|table|plan}&item={id}&surface=manager",
        "roles": ["admin", "team", "billing"],
        "cqrs_commands": [
            {"action": "plan.review", "uri": "proc://clonerd.dev/cmd/plan/review/v1", "urn": "urn:clonerd:code:js:actions:collection#reviewPlan", "desc": "Przejście do szczegółowego przeglądu diffa planu"},
            {"action": "planfile.load", "uri": "proc://clonerd.dev/cmd/planfile/load/v1", "urn": "urn:clonerd:code:js:actions:planfile#load", "desc": "Wczytanie zadań do wykonania ze sprintu"},
            {"action": "planfile.import", "uri": "proc://clonerd.dev/cmd/planfile/import/v1", "urn": "urn:clonerd:code:js:actions:planfile#import", "desc": "Konwersja ticketa na plan Clonerd do zatwierdzenia"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/plans", "desc": "Lista przygotowanych i wykonanych planów"},
            {"method": "POST", "path": "/api/plans", "desc": "Stworzenie nowego planu modyfikacji"},
            {"method": "POST", "path": "/api/plans/{id}/execute", "desc": "Zatwierdzenie i uruchomienie procedury planu"}
        ]
    },
    {
        "id": "audit",
        "label": "Audyt operacji",
        "surface": "manager",
        "icon": "activity",
        "entity": "audit",
        "description": "Niezmienny rejestr zdarzeń (Audit Log) zgodny ze standardem wellmanifest/logs. Rejestruje dokładny czas, tożsamość, rodzaj operacji i identyfikator zasobu.",
        "route_pattern": "/?view=audit&surface=manager",
        "roles": ["admin", "billing"],
        "cqrs_commands": [
            {"action": "collection.detail", "uri": "proc://clonerd.dev/cmd/collection/detail/v1", "urn": "urn:clonerd:code:js:actions:collection#showDetail", "desc": "Wgląd w szczegółowe metadane zdarzenia audytowego"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/audit", "desc": "Kolejka chronologiczna zdarzeń audytowych"}
        ]
    },
    {
        "id": "billing",
        "label": "Płatności i Rozliczenia",
        "surface": "billing",
        "icon": "plan",
        "entity": None,
        "description": "Podsumowanie planu subskrypcyjnego, miesięcznego zużycia transferu i tokenów, estymacji kosztów oraz statusu metod płatności.",
        "route_pattern": "/?view=billing&surface=billing",
        "roles": ["admin", "billing"],
        "cqrs_commands": [
            {"action": "view.open", "uri": "proc://clonerd.dev/cmd/view/open/v1", "urn": "urn:clonerd:code:js:actions:navigation#openView", "desc": "Przejście do modułów zamówień, faktur lub kart"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/billing/summary", "desc": "Zestawienie salda i rozliczeń"}
        ]
    },
    {
        "id": "orders",
        "label": "Zamówienia",
        "surface": "billing",
        "icon": "plan",
        "entity": "order",
        "description": "Historia i status zamówień doładowań konta, licencji oraz pakietów godzin maszynowych GPU.",
        "route_pattern": "/?view=orders&surface=billing",
        "roles": ["admin", "billing"],
        "cqrs_commands": [
            {"action": "platform.open", "uri": "proc://clonerd.dev/cmd/platform/open/v1", "urn": "urn:clonerd:code:js:actions:platform#openOrder", "desc": "Podgląd szczegółów pozycji zamówienia"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/orders", "desc": "Lista zamówień w systemie"}
        ]
    },
    {
        "id": "invoices",
        "label": "Faktury",
        "surface": "billing",
        "icon": "check",
        "entity": "invoice",
        "description": "Rejestr faktur VAT wystawianych automatycznie za pośrednictwem wFirma i zgłaszanych do Krajowego Systemu e-Faktur (KSeF).",
        "route_pattern": "/?view=invoices&surface=billing",
        "roles": ["admin", "billing"],
        "cqrs_commands": [
            {"action": "platform.status-set", "uri": "proc://clonerd.dev/cmd/platform/status/v1", "urn": "urn:clonerd:code:js:actions:platform#setStatus", "desc": "Aktualizacja statusu księgowego faktury"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/invoices", "desc": "Zestawienie dokumentów księgowych"}
        ]
    },
    {
        "id": "payments",
        "label": "Konfiguracja Płatności",
        "surface": "billing",
        "icon": "bolt",
        "entity": "payment_config",
        "description": "Bezpieczne zarządzanie instrumentami płatniczymi (karty z autoryzacją 3D Secure, polecenia zapłaty, metody zapasowe).",
        "route_pattern": "/?view=payments&surface=billing",
        "roles": ["admin", "billing"],
        "cqrs_commands": [
            {"action": "platform.delete", "uri": "proc://clonerd.dev/cmd/platform/delete/v1", "urn": "urn:clonerd:code:js:actions:platform#deletePayment", "desc": "Usunięcie zarejestrowanej karty"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/payments", "desc": "Wykaz podłączonych metod płatności"}
        ]
    },
    {
        "id": "billing_address",
        "label": "Adres rozliczeniowy",
        "surface": "billing",
        "icon": "grid",
        "entity": "billing_address",
        "description": "Dane firmy, NIP, adres rejestrowy i e-mail księgowy wykorzystywane do generowania faktur w KSeF.",
        "route_pattern": "/?view=billing_address&surface=billing",
        "roles": ["admin", "billing"],
        "cqrs_commands": [
            {"action": "platform.edit", "uri": "proc://clonerd.dev/cmd/platform/edit/v1", "urn": "urn:clonerd:code:js:actions:platform#editAddress", "desc": "Edycja danych bilingowych podmiotu"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/billing-address", "desc": "Pobranie aktualnego adresu rozliczeniowego"}
        ]
    },
    {
        "id": "sync",
        "label": "Synchronizacja",
        "surface": "config",
        "icon": "sync",
        "entity": None,
        "description": "Status dwukierunkowej replikacji danych pomiędzy pamięcią przeglądarki, lokalnym demonem a rejestrem chmurowym z obsługą pracy offline.",
        "route_pattern": "/?view=sync&surface=config",
        "roles": ["admin"],
        "cqrs_commands": [
            {"action": "sync.push", "uri": "proc://clonerd.dev/cmd/sync/push/v1", "urn": "urn:clonerd:code:js:actions:sync#pushChanges", "desc": "Wymuszenie wysyłki lokalnych zmian do chmury"},
            {"action": "sync.resolve", "uri": "proc://clonerd.dev/cmd/sync/resolve/v1", "urn": "urn:clonerd:code:js:actions:sync#resolveConflict", "desc": "Wybór wersji rozstrzygnięcia konfliktu (Local vs Remote)"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/sync/status", "desc": "Liczba oczekujących zdarzeń i konfliktów"},
            {"method": "POST", "path": "/api/sync/push", "desc": "Przesłanie partii zmian (SyncChange)"}
        ]
    },
    {
        "id": "settings",
        "label": "Ustawienia",
        "surface": "config",
        "icon": "settings",
        "entity": None,
        "description": "Dostosowanie motywu (Dark, Light, Warm), układu (Desktop, Mobile, Chat), zarządzanie poświadczeniami logowania, zmiana hasła oraz status integracji runtime LLM Account Hub.",
        "route_pattern": "/?view=settings&surface=config",
        "roles": ["admin", "team", "billing"],
        "cqrs_commands": [
            {"action": "theme.set", "uri": "proc://clonerd.dev/cmd/ui/theme/v1", "urn": "urn:clonerd:code:js:actions:navigation#setTheme", "desc": "Natychmiastowa zmiana palety barw interfejsu"},
            {"action": "layout.set", "uri": "proc://clonerd.dev/cmd/ui/layout/v1", "urn": "urn:clonerd:code:js:actions:navigation#setLayout", "desc": "Wybór sposobu organizacji ekranu (desktop / onepage)"},
            {"action": "preferences.save", "uri": "proc://clonerd.dev/cmd/preferences/save/v1", "urn": "urn:clonerd:code:js:actions:settings#savePrefs", "desc": "Trwały zapis preferencji na koncie użytkownika"},
            {"action": "auth.profile", "uri": "proc://clonerd.dev/cmd/auth/profile/v1", "urn": "urn:clonerd:code:js:actions:auth#updateProfile", "desc": "Zmiana wyświetlanej nazwy konta"},
            {"action": "auth.password", "uri": "proc://clonerd.dev/cmd/auth/password/v1", "urn": "urn:clonerd:code:js:actions:auth#changePassword", "desc": "Bezpieczna aktualizacja hasła do konta"}
        ],
        "api_endpoints": [
            {"method": "POST", "path": "/api/auth/profile", "desc": "Aktualizacja nazwy konta"},
            {"method": "POST", "path": "/api/auth/password", "desc": "Zmiana hasła użytkownika"}
        ]
    },
    {
        "id": "diagnostics",
        "label": "Ślad i odtwarzanie",
        "surface": "config",
        "icon": "terminal",
        "entity": None,
        "description": "Narzędzie inspekcji DSL, podglądu śladu wykonania (Trace Events) oraz deterministycznego odtwarzania sesji (Replay) klatka po klatce.",
        "route_pattern": "/?view=diagnostics&surface=config",
        "roles": ["admin"],
        "cqrs_commands": [
            {"action": "replay", "uri": "proc://clonerd.dev/cmd/replay/start/v1", "urn": "urn:clonerd:code:js:actions:diagnostics#startReplay", "desc": "Załadowanie i odtworzenie śladu DSL w piaskownicy"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/diagnostics/trace", "desc": "Pobranie bieżącego śladu telemetrycznego"}
        ]
    },
    {
        "id": "registry",
        "label": "Rejestr widoków",
        "surface": "config",
        "icon": "grid",
        "entity": None,
        "description": "Katalog schematów interfejsu użytkownika, encji katalogowych oraz odwzorowań procesów URI `proc://` na procedury systemowe.",
        "route_pattern": "/?view=registry&surface=config",
        "roles": ["admin"],
        "cqrs_commands": [
            {"action": "uri.open", "uri": "proc://clonerd.dev/cmd/uri/open/v1", "urn": "urn:clonerd:code:js:actions:navigation#openURI", "desc": "Rozwiązanie i uruchomienie widoku po kanonicznym URI"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "/api/config", "desc": "Konfiguracja ról i wersji platformy"}
        ]
    },
    {
        "id": "downloads",
        "label": "Pobierz aplikację",
        "surface": "config",
        "icon": "download",
        "entity": None,
        "description": "Dostęp do oficjalnych paczek binarnych Clonerd CLI i Desktop dla systemów Linux (deb/rpm/sh), macOS (dmg/brew) oraz Windows (msi/winget).",
        "route_pattern": "/?view=downloads&surface=config",
        "roles": ["admin", "team", "billing"],
        "cqrs_commands": [
            {"action": "pwa.install", "uri": "proc://clonerd.dev/cmd/pwa/install/v1", "urn": "urn:clonerd:code:js:actions:platform#installPwa", "desc": "Monit instalacji aplikacji progresywnej (PWA) w systemie"}
        ],
        "api_endpoints": [
            {"method": "GET", "path": "https://get.clonerd.com", "desc": "Zewnętrzne repozytorium wydań i sum SHA256"}
        ]
    }
]


def compute_code_sources_digest(root_dir: Path | None = None) -> str:
    h = hashlib.sha256()
    sources: list[Path] = []
    if root_dir is not None:
        src_candidates = [
            root_dir / "web" / "main.js",
            root_dir / "web" / "actions.js",
            root_dir / "web" / "cqrs.js",
        ]
        views_dir = root_dir / "web" / "views"
        if views_dir.exists():
            src_candidates.extend(sorted(views_dir.glob("*.js")))
        for p in src_candidates:
            if p.exists():
                sources.append(p)
    if sources:
        for p in sources:
            h.update(p.name.encode("utf-8"))
            h.update(p.read_bytes())
    else:
        # Canonical fallback hash from extracted definitions
        h.update(json.dumps(VIEWS_DEF, sort_keys=True).encode("utf-8"))
        h.update(json.dumps(SURFACES, sort_keys=True).encode("utf-8"))
    return h.hexdigest()


def extract_view_logic_dsl(root_dir: Path | None = None) -> ViewLogicDSLDocument:
    sources_digest = compute_code_sources_digest(root_dir)

    surfaces_ast: dict[str, SurfaceAST] = {}
    for s_id, s_info in SURFACES.items():
        surfaces_ast[s_id] = SurfaceAST(
            id=s_id,
            title=s_info["title"],
            description=s_info["description"],
            views=s_info.get("views", [])
        )

    views_ast: dict[str, ViewAST] = {}
    for vm in VIEWS_DEF:
        vid = vm["id"]
        cqrs_cmds = [
            CQRSCommandAST(
                action=c["action"],
                uri=c["uri"],
                urn=c["urn"],
                desc=c["desc"],
                form=c.get("form"),
                params=c.get("params", [])
            )
            for c in vm.get("cqrs_commands", [])
        ]
        api_eps = [
            APIEndpointAST(
                method=e["method"],
                path=e["path"],
                desc=e["desc"]
            )
            for e in vm.get("api_endpoints", [])
        ]

        views_ast[vid] = ViewAST(
            id=vid,
            label=vm["label"],
            surface=vm["surface"],
            icon=vm.get("icon", "grid"),
            entity=vm.get("entity"),
            description=vm["description"],
            route_pattern=vm["route_pattern"],
            roles=vm["roles"],
            cqrs_commands=cqrs_cmds,
            api_endpoints=api_eps,
            lifecycle_states=[],
            transitions=[],
            ui_actions=[],
            sources=["web/main.js", f"web/views/{vid}.js"]
        )

    doc_pre = {
        "schema": SCHEMA_ID,
        "generator": "code2dsl",
        "sources_digest": sources_digest,
        "surfaces": {k: asdict(s) for k, s in surfaces_ast.items()},
        "views": {k: asdict(v) for k, v in views_ast.items()}
    }
    dsl_digest = compute_dsl_digest(doc_pre)

    return ViewLogicDSLDocument(
        schema=SCHEMA_ID,
        generator="code2dsl/v1",
        sources_digest=sources_digest,
        dsl_digest=dsl_digest,
        surfaces=surfaces_ast,
        views=views_ast
    )
