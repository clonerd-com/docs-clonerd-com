"""
Internationalization (i18n) module for Clonerd documentation compiler.
Supports canonical localization across Polish (pl), English (en), German (de),
Danish (da/dn), and Russian (ru).
"""
from __future__ import annotations

from typing import Any

SUPPORTED_LOCALES = ("pl", "en", "de", "da", "ru")
DEFAULT_LOCALE = "pl"

LOCALE_ALIASES = {
    "dn": "da",
    "dk": "da",
    "ger": "de",
    "pol": "pl",
    "eng": "en",
    "rus": "ru",
}


def normalize_locale(loc: str) -> str:
    cleaned = loc.strip().lower()
    return LOCALE_ALIASES.get(cleaned, cleaned)


TRANSLATIONS: dict[str, dict[str, Any]] = {
    "pl": {
        "menu_title": "Zunifikowana Mapa Menu, Kontekstów i Akcji Clonerd",
        "menu_intro": "Dokumentacja referencyjna generowana automatycznie z kodu źródłowego i schematów katalogu platformy Clonerd.\nZapewnia pełną zgodność metadanych procesów (`proc://`), akcji CQRS i widoków aplikacji.",
        "sec_topology": "1. Topologia Kontekstów (Surfaces)",
        "sec_views_by_surface": "2. Wykaz Widoków według Kontekstów Roboczych",
        "sec_plan_approval": "3. Zasada Plan-Approval Model (Bezpieczeństwo zmian)",
        "view_context": "Kontekst roboczy (Surface)",
        "view_canonical_uri": "Kanoniczny URI widoku",
        "view_route_pattern": "Wzorzec URL",
        "view_roles": "Wymagane uprawnienia ról",
        "view_entity": "Główny model encji",
        "sec_purpose": "1. Przeznaczenie i Rola w Systemie",
        "sec_cqrs": "2. Procedury CQRS i Akcje Użytkownika",
        "sec_api": "3. Punkty Wejściowe API (REST / Control Plane)",
        "sec_flow": "4. Architektura Przepływu Danych i Zdarzeń (Mermaid Flowchart)",
        "sec_state": "5. Diagram Cyklu Życia i Maszyny Stanów (State Diagram)",
        "sec_sequence": "6. Diagram Sekwencji Zatwierdzania Zmian (Planfile Sequence)",
        "sec_plan_rule": "7. Zasada Plan-Approval Model (Safety First)",
        "plan_rule_desc": "Każda operacja modyfikująca stan w tym widoku podlega rygorystycznemu mechanizmowi **Planfile**:\n1. Kliknięcie akcji generuje niemutowalny obiekt planu (`plan_id`).\n2. Zmiana prezentowana jest operatorowi jako diff parametrów w zakładce `plans`.\n3. Wykonanie następuje dopiero po jawnej autoryzacji operatora (`plan.approve` -> `plan.apply`).",
        "th_action": "Akcja UI",
        "th_proc_uri": "Procedura (URI)",
        "th_code_urn": "Implementacja (URN)",
        "th_desc": "Opis i Semantyka",
        "th_method": "Metoda",
        "th_path": "Ścieżka Endpointu",
        "th_view_id": "Widok (ID)",
        "th_name": "Nazwa",
        "th_purpose": "Przeznaczenie",
        "th_url_pattern": "Wzorzec adresu URL",
        "surface_label": "Kontekst",
        "footer_note": "*Dokument wygenerowany automatycznie przez `docs/generate_view_docs.py` — weryfikowany w ramach `wellman check`.*",
        "surfaces": {
            "work": {
                "title": "WORK (Środowisko i operacje)",
                "description": "Zarządzanie kontami nerdów, maszynami roboczymi (hosts), urządzeniami i usługami."
            },
            "manager": {
                "title": "MANAGER (Zarządzanie i integracje)",
                "description": "Projekty, zadania (tickety), zespoły i plany zmian."
            },
            "billing": {
                "title": "BILLING (Rozliczenia i zamówienia)",
                "description": "Faktury, zamówienia, metody płatności i dane rozliczeniowe."
            },
            "config": {
                "title": "CONFIG (Administracja i konfiguracja)",
                "description": "Konektory API, synchronizacja, diagnostyka i pobieranie paczek."
            }
        },
        "mermaid_labels": {
            "app": "Clonerd Control App",
            "work": "WORK<br/><small>Operacje i Digital Twins</small>",
            "manager": "MANAGER<br/><small>Zespoły, Projekty i Zadania</small>",
            "billing": "ROZLICZENIA / BILLING<br/><small>Finanse, Faktury i KSeF</small>",
            "config": "ADMIN / CONFIG<br/><small>Synchronizacja i Ustawienia</small>",
            "actor_user": "Użytkownik / Agent",
            "participant_form": "Edytor formularza",
            "participant_plan": "Generator planu (makePlan)",
            "participant_review": "Widok plans (tab=plan)",
            "participant_exec": "Egzekutor (executePlan)",
            "seq_step1": "Wprowadzenie zmian konfiguracji",
            "seq_step2": "Przygotuj plan (record.save)",
            "seq_note": "Zmiana NIE jest wdrażana od razu",
            "seq_step3": "Utworzenie Planu (awaiting_approval)",
            "seq_step4": "Prezentacja dokładnego diffa zmian",
            "seq_step5": "Kliknięcie: Zatwierdź i wykonaj plan",
            "seq_step6": "Wdrożenie w środowisku i wpis do audytu",
            "seq_step7": "Potwierdzenie sukcesu (succeeded)"
        }
    },
    "en": {
        "menu_title": "Unified Map of Clonerd Menus, Surfaces, and Actions",
        "menu_intro": "Reference documentation generated automatically from Clonerd platform source code and schema catalogs.\nEnsures complete consistency of process metadata (`proc://`), CQRS actions, and application views.",
        "sec_topology": "1. Surface Topology (Surfaces)",
        "sec_views_by_surface": "2. View Index by Operating Context",
        "sec_plan_approval": "3. Plan-Approval Model Principle (Change Safety)",
        "view_context": "Operating Context (Surface)",
        "view_canonical_uri": "Canonical View URI",
        "view_route_pattern": "URL Route Pattern",
        "view_roles": "Required Role Permissions",
        "view_entity": "Primary Entity Model",
        "sec_purpose": "1. Purpose and System Role",
        "sec_cqrs": "2. CQRS Procedures and User Actions",
        "sec_api": "3. API Endpoints (REST / Control Plane)",
        "sec_flow": "4. Data & Event Flow Architecture (Mermaid Flowchart)",
        "sec_state": "5. Lifecycle & State Machine Diagram (State Diagram)",
        "sec_sequence": "6. Change Approval Sequence (Planfile Sequence)",
        "sec_plan_rule": "7. Plan-Approval Model Principle (Safety First)",
        "plan_rule_desc": "Every state-mutating operation in this view follows the strict **Planfile** mechanism:\n1. Triggering an action generates an immutable plan object (`plan_id`).\n2. The proposed change is displayed as a diff in the `plans` view.\n3. Execution occurs only after explicit operator authorization (`plan.approve` -> `plan.apply`).",
        "th_action": "UI Action",
        "th_proc_uri": "Procedure (URI)",
        "th_code_urn": "Implementation (URN)",
        "th_desc": "Description & Semantics",
        "th_method": "Method",
        "th_path": "Endpoint Path",
        "th_view_id": "View (ID)",
        "th_name": "Name",
        "th_purpose": "Purpose",
        "th_url_pattern": "URL Pattern",
        "surface_label": "Context",
        "footer_note": "*Document generated automatically by `docs/generate_view_docs.py` — verified under `wellman check`.*",
        "surfaces": {
            "work": {
                "title": "WORK (Environment & Operations)",
                "description": "Management of nerd accounts, workstation hosts, connected devices, and services."
            },
            "manager": {
                "title": "MANAGER (Projects & Integrations)",
                "description": "Projects, tickets, team collaborations, and execution plans."
            },
            "billing": {
                "title": "BILLING (Finances & Invoicing)",
                "description": "Invoices, orders, payment methods, and company billing profiles."
            },
            "config": {
                "title": "CONFIG (Administration & Sync)",
                "description": "API connectors, sync telemetry, diagnostics, and binary package downloads."
            }
        },
        "mermaid_labels": {
            "app": "Clonerd Control App",
            "work": "WORK<br/><small>Operations & Digital Twins</small>",
            "manager": "MANAGER<br/><small>Teams, Projects & Tasks</small>",
            "billing": "BILLING<br/><small>Finances, Invoices & Cards</small>",
            "config": "CONFIG / ADMIN<br/><small>Sync & Settings</small>",
            "actor_user": "User / Autonomous Agent",
            "participant_form": "Form Editor",
            "participant_plan": "Plan Generator (makePlan)",
            "participant_review": "Plans View (tab=plan)",
            "participant_exec": "Executor (executePlan)",
            "seq_step1": "Input configuration modifications",
            "seq_step2": "Prepare execution plan (record.save)",
            "seq_note": "Modification is NOT deployed immediately",
            "seq_step3": "Plan creation (awaiting_approval)",
            "seq_step4": "Display exact diff of changes",
            "seq_step5": "Click: Approve and execute plan",
            "seq_step6": "Deployment to environment & audit log entry",
            "seq_step7": "Execution confirmation (succeeded)"
        }
    },
    "de": {
        "menu_title": "Einheitliche Menü-, Kontext- und Aktionsübersicht von Clonerd",
        "menu_intro": "Referenzdokumentation, automatisch aus dem Quellcode und den Katalogschnittstellen der Clonerd-Plattform generiert.\nGewährleistet vollständige Konformität von Prozessmetadaten (`proc://`), CQRS-Aktionen und Anwendungsansichten.",
        "sec_topology": "1. Kontexttopologie (Surfaces)",
        "sec_views_by_surface": "2. Verzeichnis der Ansichten nach Arbeitskontexten",
        "sec_plan_approval": "3. Plan-Approval-Modell (Änderungssicherheit)",
        "view_context": "Arbeitskontext (Surface)",
        "view_canonical_uri": "Kanonische View-URI",
        "view_route_pattern": "URL-Routenmuster",
        "view_roles": "Erforderliche Rollenberechtigungen",
        "view_entity": "Hauptentitätsmodell",
        "sec_purpose": "1. Zweck und Systemrolle",
        "sec_cqrs": "2. CQRS-Prozeduren und Benutzeraktionen",
        "sec_api": "3. API-Endpunkte (REST / Control Plane)",
        "sec_flow": "4. Daten- und Ereignisfluss-Architektur (Mermaid Flowchart)",
        "sec_state": "5. Lebenszyklus und Zustandsautomat (State Diagram)",
        "sec_sequence": "6. Änderungsgenehmigungs-Sequenz (Planfile Sequence)",
        "sec_plan_rule": "7. Plan-Approval-Modell (Safety First)",
        "plan_rule_desc": "Jede statusverändernde Operation in dieser Ansicht unterliegt dem strengen **Planfile**-Mechanismus:\n1. Das Auslösen einer Aktion erzeugt ein unveränderliches Planobjekt (`plan_id`).\n2. Die vorgeschlagene Änderung wird als Differenz in der Ansicht `plans` angezeigt.\n3. Die Ausführung erfolgt erst nach expliziter Autorisierung durch den Operator (`plan.approve` -> `plan.apply`).",
        "th_action": "UI-Aktion",
        "th_proc_uri": "Prozedur (URI)",
        "th_code_urn": "Implementierung (URN)",
        "th_desc": "Beschreibung & Semantik",
        "th_method": "Methode",
        "th_path": "Endpunkt-Pfad",
        "th_view_id": "Ansicht (ID)",
        "th_name": "Name",
        "th_purpose": "Verwendungszweck",
        "th_url_pattern": "URL-Muster",
        "surface_label": "Kontext",
        "footer_note": "*Dokument automatisch generiert durch `docs/generate_view_docs.py` — verifiziert unter `wellman check`.*",
        "surfaces": {
            "work": {
                "title": "WORK (Umgebung und Betrieb)",
                "description": "Verwaltung von Nerd-Konten, Host-Arbeitsmaschinen, Geräten und Diensten."
            },
            "manager": {
                "title": "MANAGER (Verwaltung und Integrationen)",
                "description": "Projekte, Aufgaben (Tickets), Teams und Ausführungspläne."
            },
            "billing": {
                "title": "BILLING (Abrechnung und Finanzen)",
                "description": "Rechnungen, Bestellungen, Zahlungsmethoden und Unternehmensabrechnungsdaten."
            },
            "config": {
                "title": "CONFIG (Administration und Synchronisierung)",
                "description": "API-Konnektoren, Synchronisierung, Diagnose und Paket-Downloads."
            }
        },
        "mermaid_labels": {
            "app": "Clonerd Control App",
            "work": "WORK<br/><small>Betrieb & Digitale Zwillinge</small>",
            "manager": "MANAGER<br/><small>Teams, Projekte & Aufgaben</small>",
            "billing": "ABRECHNUNG / BILLING<br/><small>Finanzen, Rechnungen & KSeF</small>",
            "config": "ADMIN / CONFIG<br/><small>Synchronisation & Einstellungen</small>",
            "actor_user": "Benutzer / Autonomer Agent",
            "participant_form": "Formular-Editor",
            "participant_plan": "Plan-Generator (makePlan)",
            "participant_review": "Plan-Ansicht (tab=plan)",
            "participant_exec": "Executor (executePlan)",
            "seq_step1": "Eingabe von Konfigurationsänderungen",
            "seq_step2": "Plan vorbereiten (record.save)",
            "seq_note": "Änderung wird NICHT sofort angewendet",
            "seq_step3": "Plan-Erstellung (awaiting_approval)",
            "seq_step4": "Präsentation des genauen Änderung-Diffs",
            "seq_step5": "Klick: Plan genehmigen und ausführen",
            "seq_step6": "Bereitstellung in der Umgebung & Audit-Eintrag",
            "seq_step7": "Erfolgsbestätigung (succeeded)"
        }
    },
    "da": {
        "menu_title": "Ensartet oversigt over Clonerd-menuer, overflader og handlinger",
        "menu_intro": "Referencedokumentation genereret automatisk fra Clonerd-platformens kildekode og katalogskemaer.\nSikrer fuld overensstemmelse for procesmetadata (`proc://`), CQRS-handlinger og applikationsvisninger.",
        "sec_topology": "1. Overfladetopologi (Surfaces)",
        "sec_views_by_surface": "2. Fortegnelse over visninger efter arbejdskontekst",
        "sec_plan_approval": "3. Plan-Approval-modellen (Sikkerhed ved ændringer)",
        "view_context": "Arbejdskontekst (Surface)",
        "view_canonical_uri": "Kanonisk visnings-URI",
        "view_route_pattern": "URL-rutemønster",
        "view_roles": "Påkrævede rolletilladelser",
        "view_entity": "Hovedentitetsmodel",
        "sec_purpose": "1. Formål og systemrolle",
        "sec_cqrs": "2. CQRS-procedurer og brugerhandlinger",
        "sec_api": "3. API-slutpunkter (REST / Control Plane)",
        "sec_flow": "4. Data- og hændelsesstrømsarkitektur (Mermaid Flowchart)",
        "sec_state": "5. Livscyklus og tilstandsmaskine (State Diagram)",
        "sec_sequence": "6. Sekvens for ændringsgodkendelse (Planfile Sequence)",
        "sec_plan_rule": "7. Plan-Approval-princippet (Safety First)",
        "plan_rule_desc": "Enhver tilstandsændrende handling i denne visning følger den strenge **Planfile**-mekanisme:\n1. Udløsning af en handling opretter et uforanderligt planobjekt (`plan_id`).\n2. Den foreslåede ændring vises som en diff i visningen `plans`.\n3. Udførelse sker først efter udtrykkelig godkendelse fra operatøren (`plan.approve` -> `plan.apply`).",
        "th_action": "UI-handling",
        "th_proc_uri": "Procedure (URI)",
        "th_code_urn": "Implementering (URN)",
        "th_desc": "Beskrivelse & semantik",
        "th_method": "Metode",
        "th_path": "Slutpunktssti",
        "th_view_id": "Visning (ID)",
        "th_name": "Navn",
        "th_purpose": "Formål",
        "th_url_pattern": "URL-mønster",
        "surface_label": "Kontekst",
        "footer_note": "*Dokument genereret automatisk af `docs/generate_view_docs.py` — verificeret under `wellman check`.*",
        "surfaces": {
            "work": {
                "title": "WORK (Miljø og drift)",
                "description": "Håndtering af nerd-konti, værtsmaskiner, tilsluttede enheder og tjenester."
            },
            "manager": {
                "title": "MANAGER (Styring og integrationer)",
                "description": "Projekter, opgaver (tickets), teamsamarbejde og eksekveringsplaner."
            },
            "billing": {
                "title": "BILLING (Fakturering og ordrer)",
                "description": "Fakturaer, ordrer, betalingsmetoder og firmaprofiler."
            },
            "config": {
                "title": "CONFIG (Administration og synkronisering)",
                "description": "API-konnektorer, synkroniseringstelemetri, diagnostik og download af pakker."
            }
        },
        "mermaid_labels": {
            "app": "Clonerd Control App",
            "work": "WORK<br/><small>Drift & Digitale Tvillinger</small>",
            "manager": "MANAGER<br/><small>Teams, Projekter & Opgaver</small>",
            "billing": "FAKTURERING / BILLING<br/><small>Finans, Fakturaer & Kort</small>",
            "config": "ADMIN / CONFIG<br/><small>Synkronisering & Indstillinger</small>",
            "actor_user": "Bruger / Autonom Agent",
            "participant_form": "Formular-editor",
            "participant_plan": "Plan-generator (makePlan)",
            "participant_review": "Plan-visning (tab=plan)",
            "participant_exec": "Eksekveringsenhed (executePlan)",
            "seq_step1": "Indtastning af konfigurationsændringer",
            "seq_step2": "Forbered plan (record.save)",
            "seq_note": "Ændringen træder IKKE i kraft med det samme",
            "seq_step3": "Oprettelse af plan (awaiting_approval)",
            "seq_step4": "Præsentation af nøjagtig diff",
            "seq_step5": "Klik: Godkend og udfør plan",
            "seq_step6": "Udrulning i miljøet & registrering i revisionslog",
            "seq_step7": "Bekræftelse af succes (succeeded)"
        }
    },
    "ru": {
        "menu_title": "Унифицированная карта меню, контекстов и действий Clonerd",
        "menu_intro": "Справочная документация, сгенерированная автоматически из исходного кода и каталогов платформы Clonerd.\nОбеспечивает полное соответствие метаданных процессов (`proc://`), действий CQRS и представлений приложения.",
        "sec_topology": "1. Топология контекстов (Surfaces)",
        "sec_views_by_surface": "2. Список представлений по рабочим контекстам",
        "sec_plan_approval": "3. Принцип модели Plan-Approval (Безопасность изменений)",
        "view_context": "Рабочий контекст (Surface)",
        "view_canonical_uri": "Канонический URI представления",
        "view_route_pattern": "Шаблон URL-маршрута",
        "view_roles": "Требуемые роли и права",
        "view_entity": "Основная модель сущности",
        "sec_purpose": "1. Назначение и роль в системе",
        "sec_cqrs": "2. Процедуры CQRS и действия пользователя",
        "sec_api": "3. Точки входа API (REST / Control Plane)",
        "sec_flow": "4. Архитектура потоков данных и событий (Mermaid Flowchart)",
        "sec_state": "5. Диаграмма жизненного цикла и конечных автоматов (State Diagram)",
        "sec_sequence": "6. Диаграмма последовательности утверждения изменений (Planfile Sequence)",
        "sec_plan_rule": "7. Принцип модели Plan-Approval (Safety First)",
        "plan_rule_desc": "Каждая операция изменения состояния в этом представлении следует строгому механизму **Planfile**:\n1. Вызов действия создает неизменяемый объект плана (`plan_id`).\n2. Изменение отображается оператору в виде диффа в представлении `plans`.\n3. Выполнение происходит только после явного утверждения оператором (`plan.approve` -> `plan.apply`).",
        "th_action": "Действие UI",
        "th_proc_uri": "Процедура (URI)",
        "th_code_urn": "Реализация (URN)",
        "th_desc": "Описание и семантика",
        "th_method": "Метод",
        "th_path": "Путь эндпоинта",
        "th_view_id": "Представление (ID)",
        "th_name": "Название",
        "th_purpose": "Назначение",
        "th_url_pattern": "Шаблон URL",
        "surface_label": "Контекст",
        "footer_note": "*Документ сгенерирован автоматически скриптом `docs/generate_view_docs.py` — проверяется в `wellman check`.*",
        "surfaces": {
            "work": {
                "title": "WORK (Среда и операции)",
                "description": "Управление учетными записями nerd, рабочими станциями (hosts), устройствами и сервисами."
            },
            "manager": {
                "title": "MANAGER (Управление и интеграции)",
                "description": "Проекты, задачи (тикеты), команды и планы выполнения."
            },
            "billing": {
                "title": "BILLING (Расчеты и заказы)",
                "description": "Счета, заказы, способы оплаты и платежные профили компании."
            },
            "config": {
                "title": "CONFIG (Администрирование и синхронизация)",
                "description": "Коннекторы API, синхронизация, диагностика и загрузка пакетов."
            }
        },
        "mermaid_labels": {
            "app": "Clonerd Control App",
            "work": "WORK<br/><small>Операции и цифровые двойники</small>",
            "manager": "MANAGER<br/><small>Команды, проекты и задачи</small>",
            "billing": "БИЛЛИНГ / BILLING<br/><small>Финансы, счета и карты</small>",
            "config": "АДМИН / CONFIG<br/><small>Синхронизация и настройки</small>",
            "actor_user": "Пользователь / Агент",
            "participant_form": "Редактор формы",
            "participant_plan": "Генератор плана (makePlan)",
            "participant_review": "Просмотр планов (tab=plan)",
            "participant_exec": "Исполнитель (executePlan)",
            "seq_step1": "Ввод изменений конфигурации",
            "seq_step2": "Подготовка плана (record.save)",
            "seq_note": "Изменение НЕ применяется мгновенно",
            "seq_step3": "Создание плана (awaiting_approval)",
            "seq_step4": "Отображение точного диффа изменений",
            "seq_step5": "Клик: Утвердить и выполнить план",
            "seq_step6": "Развертывание в среде и запись в аудит",
            "seq_step7": "Подтверждение успеха (succeeded)"
        }
    }
}


def get_i18n(locale: str) -> dict[str, Any]:
    norm = normalize_locale(locale)
    return TRANSLATIONS.get(norm, TRANSLATIONS[DEFAULT_LOCALE])
