#!/usr/bin/env python3
"""
Automated documentation generator and validator for Clonerd views, menu, and CQRS actions.
Ensures zero legacy docs by checking code against generated markdown and static HTML with Mermaid diagrams.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

DOCS_ROOT = Path(__file__).resolve().parents[1]
VIEWS_DIR = DOCS_ROOT / "docs" / "views"
PUBLIC_VIEWS_DIR = DOCS_ROOT / "public" / "views"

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


def generate_view_mermaid_flow(view: dict[str, Any]) -> str:
    surface = view["surface"]
    label = view["label"]
    actions = view["cqrs_commands"]
    action_nodes = "\n".join([f'        A_{i}["{a["action"]}<br/><small>{a["desc"]}</small>"]' for i, a in enumerate(actions)])
    action_edges = "\n".join([f'        V --> A_{i}' for i, a in enumerate(actions)])
    return f"""flowchart TD
    subgraph S["Kontekst: {surface.upper()}"]
        V["Widok: {label}<br/><code>?view={view['id']}</code>"]
    end
    subgraph Actions["Dostępne akcje i procedury CQRS"]
{action_nodes}
    end
{action_edges}
"""


def generate_view_mermaid_state(view: dict[str, Any]) -> str:
    if view["id"] == "plans":
        return """stateDiagram-v2
    [*] --> Draft : Intencja użytkownika
    Draft --> AwaitingApproval : Przygotuj plan (record.save)
    AwaitingApproval --> ReviewDiff : Podgląd zmian (?tab=plan)
    ReviewDiff --> Succeeded : Zatwierdź i wykonaj
    ReviewDiff --> Cancelled : Odrzuć plan
    Succeeded --> AuditRecord : Zapis do rejestru audytu
    Cancelled --> [*]
    AuditRecord --> [*]
"""
    elif view["id"] == "accounts":
        return """stateDiagram-v2
    [*] --> ListCards : Otwarcie listy nerdów
    ListCards --> AddNerd : Kliknij Dodaj Nerda
    AddNerd --> FetchProjects : Pobierz projekty z API
    FetchProjects --> FillForm : Wybór projektu i usług
    FillForm --> PlanCreation : Przygotuj plan
    PlanCreation --> ApprovedRuntime : Zatwierdzenie planu
    ApprovedRuntime --> ActiveTwin : Nerd aktywny w środowisku
    ActiveTwin --> [*]
"""
    elif view["id"] == "manager":
        return """stateDiagram-v2
    [*] --> KanbanBoard : Podgląd tablicy sprintu
    KanbanBoard --> Backlog : Zadanie zintegrowane
    Backlog --> InProgress : Rozpoczęcie prac (Agent / Dev)
    InProgress --> Review : Testy i weryfikacja
    Review --> Done : Zatwierdzenie i wdrożenie
    Done --> [*]
"""
    else:
        return f"""stateDiagram-v2
    [*] --> Idle : Wejście do widoku {view['label']}
    Idle --> FormOrFilter : Interakcja z kontrolkami
    FormOrFilter --> CQRSCommand : Wywołanie akcji
    CQRSCommand --> StateUpdated : Aktualizacja stanu i API
    StateUpdated --> Idle : Odświeżenie widoku
"""


def generate_view_mermaid_sequence(view: dict[str, Any]) -> str:
    first_cmd = view["cqrs_commands"][0]["action"] if view["cqrs_commands"] else "view.open"
    return f"""sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant UI as Interfejs ({view['label']})
    participant CQRS as Dyspozytor CQRS
    participant API as Backend API (:8891)
    participant DB as Baza / Runtime

    U->>UI: Kliknięcie / Wywołanie akcji [{first_cmd}]
    UI->>CQRS: dispatch('{first_cmd}', data)
    CQRS->>API: Żądanie HTTP REST / RPC
    API->>DB: Mutacja / Odczyt stanu
    DB-->>API: Potwierdzenie zapisu
    API-->>CQRS: Wynik operacji + ślad zdarzenia
    CQRS-->>UI: Aktualizacja stanu (state)
    UI-->>U: Re-render widoku i powiadomienie (toast)
"""


def generate_markdown(view: dict[str, Any]) -> str:
    frontmatter = {
        "schema": "wellmanifest.view-doc/v1",
        "id": view["id"],
        "label": view["label"],
        "surface": view["surface"],
        "entity": view["entity"],
        "uri": f"proc://clonerd.com/ui/{view['id']}/v1",
        "urn": f"urn:clonerd:code:js:views:{view['id']}",
        "route_pattern": view["route_pattern"],
        "roles": view["roles"],
        "cqrs_commands": view["cqrs_commands"],
        "api_endpoints": view["api_endpoints"]
    }
    
    yaml_header = json.dumps(frontmatter, indent=2, ensure_ascii=False)
    
    actions_table = "\n".join([
        f"| `{a['action']}` | `{a['uri']}` | `{a['urn']}` | {a['desc']} |"
        for a in view["cqrs_commands"]
    ])
    
    api_table = "\n".join([
        f"| `{ep['method']}` | `{ep['path']}` | {ep['desc']} |"
        for ep in view["api_endpoints"]
    ])

    flow_diagram = generate_view_mermaid_flow(view)
    state_diagram = generate_view_mermaid_state(view)
    seq_diagram = generate_view_mermaid_sequence(view)

    return f"""---
# Metadane widoku i mapowanie procesów w systemie Clonerd
{yaml_header}
---

# {view['label']} (`view={view['id']}`)

> **Kontekst roboczy (Surface):** `{view['surface'].upper()}`  
> **Kanoniczny URI widoku:** `proc://clonerd.com/ui/{view['id']}/v1`  
> **Kanoniczny URN implementacji:** `urn:clonerd:code:js:views:{view['id']}`  
> **Wzorzec adresu URL:** `{view['route_pattern']}`  
> **Dozwolone role:** {', '.join([f'`{r}`' for r in view['roles']])}

---

## 1. Cel i przeznaczenie widoku

{view['description']}

---

## 2. Diagramy architektury i przepływu

### A. Struktura nawigacji i podpięte procedury
```mermaid
{flow_diagram}
```

### B. Cykl życia i maszyna stanów
```mermaid
{state_diagram}
```

### C. Sekwencja wywołania CQRS
```mermaid
{seq_diagram}
```

---

## 3. Zarejestrowane polecenia CQRS (Akcje UI)

| Akcja (`data-action`) | Procedura URI (`proc://`) | URN w kodzie | Opis działania |
|---|---|---|---|
{actions_table}

---

## 4. Powiązane endpointy API

| Metoda | Ścieżka | Opis |
|---|---|---|
{api_table}

---

## 5. Jak używać tego widoku w praktyce

1. **Nawigacja:** Możesz wejść bezpośrednio pod adres URL `{view['route_pattern']}` lub wybrać kontekst **{view['surface'].upper()}** w lewym górnym menu.
2. **Bezpieczeństwo zmian:** Każda mutacja stanu (edycja, dodawanie, usuwanie) nie jest wykonywana bezkrytycznie — tworzony jest formalny **Plan**, który można zweryfikować w widoku `plans`.
3. **Automatyzacja:** Wszystkie procedury posiadają identyfikatory URI `proc://`, co pozwala na ich sterowanie przez autonomicznego agenta w trybie **AUTO** lub poprzez paletę komend (`Ctrl+K`).
"""


def generate_html_page(view: dict[str, Any]) -> str:
    md_content = generate_markdown(view)
    actions_rows = "".join([
        f"<tr><td><code>{a['action']}</code></td><td><code>{a['uri']}</code></td><td><code>{a['urn']}</code></td><td>{a['desc']}</td></tr>"
        for a in view["cqrs_commands"]
    ])
    api_rows = "".join([
        f"<tr><td><span class='badge'>{ep['method']}</span></td><td><code>{ep['path']}</code></td><td>{ep['desc']}</td></tr>"
        for ep in view["api_endpoints"]
    ])
    
    flow_diagram = generate_view_mermaid_flow(view)
    state_diagram = generate_view_mermaid_state(view)
    seq_diagram = generate_view_mermaid_sequence(view)

    sidebar_links = "".join([
        f"<a href='/views/{v['id']}' class='nav-link {'active' if v['id'] == view['id'] else ''}'>{v['label']} <small class='muted'>({v['surface']})</small></a>"
        for v in VIEWS_DEF
    ])

    return f"""<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{view['label']} — Dokumentacja Clonerd</title>
  <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
  <script>mermaid.initialize({{startOnLoad: true, theme: 'dark'}});</script>
  <style>
    :root {{
      --bg: #0d1117;
      --sidebar-bg: #161b22;
      --card-bg: #21262d;
      --border: #30363d;
      --text: #c9d1d9;
      --text-bright: #f0f6fc;
      --text-muted: #8b949e;
      --accent: #58a6ff;
      --accent-hover: #79c0ff;
      --code-bg: #161b22;
      --font-mono: 'JetBrains Mono', 'Fira Code', monospace;
      --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: var(--font-sans);
      background-color: var(--bg);
      color: var(--text);
      line-height: 1.6;
      display: flex;
      min-height: 100vh;
    }}
    aside.sidebar {{
      width: 280px;
      background: var(--sidebar-bg);
      border-right: 1px solid var(--border);
      padding: 24px 16px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      position: sticky;
      top: 0;
      height: 100vh;
      overflow-y: auto;
    }}
    .brand {{
      display: flex;
      align-items: center;
      gap: 10px;
      color: var(--text-bright);
      font-size: 1.15rem;
      font-weight: 700;
      text-decoration: none;
    }}
    .brand-badge {{
      font-size: 0.75rem;
      background: #1f6feb22;
      color: var(--accent);
      border: 1px solid #1f6feb66;
      padding: 2px 6px;
      border-radius: 4px;
      text-transform: uppercase;
    }}
    .nav-section {{
      display: flex;
      flex-direction: column;
      gap: 4px;
    }}
    .nav-title {{
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      color: var(--text-muted);
      letter-spacing: 0.5px;
      margin-top: 10px;
      margin-bottom: 4px;
    }}
    .nav-link {{
      color: var(--text);
      text-decoration: none;
      font-size: 0.88rem;
      padding: 6px 10px;
      border-radius: 6px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      transition: background 0.15s, color 0.15s;
    }}
    .nav-link:hover, .nav-link.active {{
      background: var(--card-bg);
      color: var(--accent-hover);
    }}
    main.content {{
      flex: 1;
      padding: 40px 48px;
      max-width: 1040px;
    }}
    h1 {{ font-size: 2rem; color: var(--text-bright); margin-bottom: 8px; }}
    h2 {{ font-size: 1.35rem; color: var(--text-bright); margin-top: 32px; margin-bottom: 12px; border-bottom: 1px solid var(--border); padding-bottom: 6px; }}
    h3 {{ font-size: 1.1rem; color: var(--text-bright); margin-top: 20px; margin-bottom: 8px; }}
    p {{ margin-bottom: 16px; }}
    code {{
      font-family: var(--font-mono);
      font-size: 0.86em;
      background: var(--code-bg);
      padding: 2px 6px;
      border-radius: 4px;
      border: 1px solid var(--border);
      color: #7ee787;
    }}
    .meta-box {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 16px 20px;
      margin-bottom: 24px;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 12px;
    }}
    .meta-item strong {{ display: block; font-size: 0.8rem; color: var(--text-muted); text-transform: uppercase; }}
    .diagram-box {{
      background: #090d13;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 20px;
      margin: 16px 0 24px;
      overflow-x: auto;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 16px 0 24px;
      font-size: 0.88rem;
    }}
    th, td {{
      border: 1px solid var(--border);
      padding: 8px 12px;
      text-align: left;
    }}
    th {{ background: var(--card-bg); color: var(--text-bright); }}
    .badge {{
      background: #23863622;
      color: #3fb950;
      border: 1px solid #23863666;
      padding: 2px 6px;
      border-radius: 4px;
      font-size: 0.75rem;
      font-weight: 700;
    }}
    .back-btn {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      margin-bottom: 16px;
      color: var(--accent);
      text-decoration: none;
      font-size: 0.9rem;
    }}
    .back-btn:hover {{ text-decoration: underline; }}
  </style>
</head>
<body>
  <aside class="sidebar">
    <a href="/" class="brand">
      <span>Clonerd Docs</span>
      <span class="brand-badge">API &amp; UI</span>
    </a>
    <nav class="nav-section">
      <div class="nav-title">Nawigacja widoków</div>
      {sidebar_links}
      <div class="nav-title">Powrót do aplikacji</div>
      <a href="https://app.clonerd.com.local/?view={view['id']}&surface={view['surface']}" class="nav-link" target="_blank">Otwórz w Clonerd App &rarr;</a>
    </nav>
  </aside>

  <main class="content">
    <a href="/views" class="back-btn">&larr; Wszystkie widoki i mapa menu</a>
    <h1>{view['label']}</h1>
    <p>{view['description']}</p>

    <div class="meta-box">
      <div class="meta-item">
        <strong>Kontekst (Surface)</strong>
        <span><code>{view['surface'].upper()}</code></span>
      </div>
      <div class="meta-item">
        <strong>Kanoniczny URI</strong>
        <span><code>proc://clonerd.com/ui/{view['id']}/v1</code></span>
      </div>
      <div class="meta-item">
        <strong>URN Implementacji</strong>
        <span><code>urn:clonerd:code:js:views:{view['id']}</code></span>
      </div>
      <div class="meta-item">
        <strong>Wzorzec URL</strong>
        <span><code>{view['route_pattern']}</code></span>
      </div>
    </div>

    <h2>1. Diagramy Procesów i Architektury</h2>
    
    <h3>A. Topologia nawigacji i wywołań akcji</h3>
    <div class="diagram-box">
      <div class="mermaid">
{flow_diagram}
      </div>
    </div>

    <h3>B. Maszyna stanów i cykl życia operacji</h3>
    <div class="diagram-box">
      <div class="mermaid">
{state_diagram}
      </div>
    </div>

    <h3>C. Sekwencja wykonania CQRS</h3>
    <div class="diagram-box">
      <div class="mermaid">
{seq_diagram}
      </div>
    </div>

    <h2>2. Zarejestrowane Polecenia CQRS</h2>
    <table>
      <thead>
        <tr><th>Akcja UI</th><th>Procedura URI</th><th>URN w kodzie</th><th>Opis</th></tr>
      </thead>
      <tbody>
        {actions_rows}
      </tbody>
    </table>

    <h2>3. Powiązane Endpointy API</h2>
    <table>
      <thead>
        <tr><th>Metoda</th><th>Ścieżka REST</th><th>Opis</th></tr>
      </thead>
      <tbody>
        {api_rows}
      </tbody>
    </table>
  </main>
</body>
</html>
"""


def generate_unified_index() -> str:
    sections = []
    for s_key, s_data in SURFACES.items():
        v_list = [v for v in VIEWS_DEF if v["id"] in s_data["views"]]
        cards = "\n".join([
            f"- **[{v['label']}](./views/{v['id']}.md)** (`view={v['id']}`): {v['description']}"
            for v in v_list
        ])
        sections.append(f"""### Kontekst: {s_data['title']}
{s_data['description']}

{cards}
""")

    sections_text = "\n".join(sections)
    return f"""# Zunifikowana Mapa Menu, Kontekstów i Akcji Clonerd

Dokumentacja referencyjna generowana automatycznie z kodu źródłowego i schematów katalogu platformy Clonerd.
Zapewnia pełną zgodność metadanych procesów (`proc://`), akcji CQRS i widoków aplikacji.

---

## 1. Topologia Kontekstów (Surfaces)

```mermaid
flowchart TD
    App["Clonerd Control App"]
    App --> W["WORK<br/><small>Operacje i Digital Twins</small>"]
    App --> M["MANAGER<br/><small>Zespoły, Projekty i Zadania</small>"]
    App --> B["ROZLICZENIA / BILLING<br/><small>Finanse, Faktury i KSeF</small>"]
    App --> C["ADMIN / CONFIG<br/><small>Synchronizacja i Ustawienia</small>"]

    W --> W1["overview (Przegląd)"]
    W --> W2["services (Usługi i Aplikacje)"]
    W --> W3["accounts (Moje nerdy)"]
    W --> W4["hosts (Hosty i Maszyny)"]
    W --> W5["devices (Urządzenia)"]

    M --> M1["manager (Projekty i Tickety)"]
    M --> M2["teams (Zespoły)"]
    M --> M3["connectors (Połączenia API)"]
    M --> M4["plans (Plany wykonania)"]
    M --> M5["audit (Audyt operacji)"]

    B --> B1["billing (Płatności)"]
    B --> B2["orders (Zamówienia)"]
    B --> B3["invoices (Faktury)"]
    B --> B4["payments (Karty)"]
    B --> B5["billing_address (Adres firmy)"]

    C --> C1["connectors (Konektory)"]
    C --> C2["sync (Synchronizacja)"]
    C --> C3["settings (Ustawienia)"]
    C --> C4["diagnostics (Ślad DSL)"]
    C --> C5["registry (Rejestr widoków)"]
    C --> C6["downloads (Pobieranie)"]
```

---

## 2. Wykaz Widoków według Kontekstów Roboczych

{sections_text}

---

## 3. Zasada Plan-Approval Model (Bezpieczeństwo zmian)

```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik / Agent
    participant Form as Edytor formularza
    participant Plan as Generator planu (makePlan)
    participant Review as Widok plans (tab=plan)
    participant Exec as Egzekutor (executePlan)

    U->>Form: Wprowadzenie zmian konfiguracji
    Form->>Plan: Przygotuj plan (record.save)
    Note over Plan: Zmiana NIE jest wdrażana od razu
    Plan-->>Review: Utworzenie Planu (awaiting_approval)
    Review-->>U: Prezentacja dokładnego diffa zmian
    U->>Exec: Kliknięcie: Zatwierdź i wykonaj plan
    Exec->>Exec: Wdrożenie w środowisku i wpis do audytu
    Exec-->>U: Potwierdzenie sukcesu (succeeded)
```

---

*Dokument wygenerowany automatycznie przez `docs/generate_view_docs.py` — weryfikowany w ramach `wellman check`.*
"""


def main():
    check_mode = "--check" in sys.argv
    VIEWS_DIR.mkdir(parents=True, exist_ok=True)
    PUBLIC_VIEWS_DIR.mkdir(parents=True, exist_ok=True)

    changes_needed = 0

    # 1. Generate master index
    master_md = generate_unified_index()
    master_path = DOCS_ROOT / "docs" / "MENU_AND_ACTIONS.md"
    if check_mode:
        if not master_path.exists() or master_path.read_text(encoding="utf-8") != master_md:
            changes_needed += 1
            print(f"[CHECK FAIL] Out of date: {master_path}")
    else:
        master_path.write_text(master_md, encoding="utf-8")

    # 2. Generate per-view markdown and HTML
    for view in VIEWS_DEF:
        v_md = generate_markdown(view)
        v_md_path = VIEWS_DIR / f"{view['id']}.md"
        
        v_html = generate_html_page(view)
        v_html_dir = PUBLIC_VIEWS_DIR / view["id"]
        v_html_dir.mkdir(parents=True, exist_ok=True)
        v_html_path = v_html_dir / "index.html"

        if check_mode:
            if not v_md_path.exists() or v_md_path.read_text(encoding="utf-8") != v_md:
                changes_needed += 1
                print(f"[CHECK FAIL] Out of date: {v_md_path}")
            if not v_html_path.exists() or v_html_path.read_text(encoding="utf-8") != v_html:
                changes_needed += 1
                print(f"[CHECK FAIL] Out of date: {v_html_path}")
        else:
            v_md_path.write_text(v_md, encoding="utf-8")
            v_html_path.write_text(v_html, encoding="utf-8")

    # 3. Generate public/views/index.html (directory portal)
    portal_cards = "\n".join([
        f"""<a href="/views/{v['id']}" class="card">
            <h3>{v['label']}</h3>
            <p><strong>{v['surface'].upper()}</strong> · <code>proc://clonerd.com/ui/{v['id']}/v1</code></p>
            <p>{v['description']}</p>
        </a>"""
        for v in VIEWS_DEF
    ])
    views_portal_html = f"""<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="UTF-8">
  <title>Katalog Widoków i Akcji — Clonerd Docs</title>
  <link rel="stylesheet" href="/index.html">
  <style>
    body {{ background: #0d1117; color: #c9d1d9; font-family: -apple-system, sans-serif; padding: 40px; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 16px; margin-top: 24px; }}
    .card {{ background: #21262d; border: 1px solid #30363d; border-radius: 8px; padding: 18px; text-decoration: none; color: inherit; transition: transform .15s, border-color .15s; }}
    .card:hover {{ transform: translateY(-2px); border-color: #58a6ff; }}
    .card h3 {{ color: #f0f6fc; margin-bottom: 8px; }}
    .card code {{ color: #7ee787; font-size: 0.85em; }}
    a.back {{ color: #58a6ff; text-decoration: none; }}
  </style>
</head>
<body>
  <a href="/" class="back">&larr; Strona główna dokumentacji</a>
  <h1 style="color:#f0f6fc;margin-top:16px;">Katalog Widoków, Procesów URI i Diagramów Clonerd</h1>
  <p>Wybierz widok poniżej, aby zapoznać się z jego przeznaczeniem, zarejestrowanymi procedurami <code>proc://</code> oraz diagramami Mermaid:</p>
  <div class="grid">
    {portal_cards}
  </div>
</body>
</html>
"""
    portal_path = PUBLIC_VIEWS_DIR / "index.html"
    if check_mode:
        if not portal_path.exists() or portal_path.read_text(encoding="utf-8") != views_portal_html:
            changes_needed += 1
            print(f"[CHECK FAIL] Out of date: {portal_path}")
    else:
        portal_path.write_text(views_portal_html, encoding="utf-8")

    if check_mode:
        if changes_needed > 0:
            print(f"FAILED: {changes_needed} documentation files need regeneration. Run without --check.")
            sys.exit(1)
        else:
            print(f"PASSED: All {len(VIEWS_DEF)} views, actions, and diagrams are up to date.")
            sys.exit(0)
    else:
        print(f"SUCCESS: Generated documentation, diagrams, and HTML for {len(VIEWS_DEF)} views in {DOCS_ROOT}.")


if __name__ == "__main__":
    main()
