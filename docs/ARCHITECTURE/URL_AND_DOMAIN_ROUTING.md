---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "url_and_domain_routing_architecture",
  "kind": "service",
  "version": 1,
  "title": "Architektura Routingu Domenowego i Separacja Środowisk",
  "status": "accepted",
  "owner": "clonerd-com/docs-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-25",
  "source_revision": "eb8b52b5f3d80c2581870c307f30ad0751c49bc4",
  "priority": "P2",
  "evidence": ["Caddyfile", "compose.yml"]
}
---

# Architektura Routingu Domenowego i Separacja Środowisk

<!-- docs:section summary -->
## Cel i rezultat

Opis architektury subdomenowej, projekcji modułowych ekosystemu Clonerd, separacji domen deweloperskich (`*.local`) od produkcyjnych (`*.clonerd.com`) oraz współdzielenia sesji SSO w oparciu o bezpieczne pliki cookie i protokół TLS.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Przegląd Projekcji Domenowych

Clonerd stosuje modułową architekturę wielodomenową. Każda granica funkcjonalna posiada dedykowaną subdomenę:

| Domena | Środowisko Lokalne (`*.local`) | Repozytorium | Odpowiedzialność |
|---|---|---|---|
| `www.clonerd.com` | `www.local` | `www-clonerd-com` | Prezentacja produktu, landing page |
| `app.clonerd.com` | `app.local` | `app-clonerd-com` / `app` | Progressive Web App (PWA) workspace & twin control |
| `user.clonerd.com` | `user.local` | `user-clonerd-com` | Tożsamość, zarządzanie tenantem, auth |
| `docs.clonerd.com` | `docs.local` | `docs-clonerd-com` | Centralny portal dokumentacji i runbooków |
| `api.clonerd.com` | `api.local` | `api-clonerd-com` / `api` | Zunifikowana brama REST / CQRS / gRPC-Web |
| `status.clonerd.com` | `status.local` | `status-clonerd-com` | Metryki dostępności i roczny kalendarz SLA |
| `get.clonerd.com` | `get.local` | `get-clonerd-com` | Dystrybucja wydań binarnych i instalatorów |
| `download.clonerd.com` | `download.local` | `download-clonerd-com` | Przekierowanie kompatybilności do `get` |
| `proxy.clonerd.com` | `proxy.local` | `proxy-clonerd-com` | Bramka proxy AI i LiteLLM |
| `admin.clonerd.com` | `admin.local` | `admin-clonerd-com` | Panel administracyjny zespołów (wymaga planu Teams) |
| `pay.clonerd.com` | `pay.local` | `pay-clonerd-com` | Bramka rozliczeniowa subskrypcji i płatności |

### 2. Kontrola Dostępu i Współdzielenie Sesji SSO

- Ciasteczka sesyjne SSO (`clonerd_session`) posiadają atrybuty `Domain=.clonerd.com` (lub `.local` w dev) oraz `SameSite=Lax`.
- Konta darmowe mają dostęp do `user.clonerd.com` oraz `app.clonerd.com`.
- Dostęp do `admin.clonerd.com` jest bramkowany przez `Teams.check_admin_entitlements`.

### 3. Separacja Środowisk: `*.local` vs `*.clonerd.com`

- **Środowisko Lokalne (`*.local`):**
  - Wszystkie subdomeny deweloperskie mapowane są na `127.0.0.1` w `/etc/hosts`.
  - Caddy generuje lokalny Root CA zaufany przez system operacyjny.
- **Środowisko Produkcyjne (`*.clonerd.com`):**
  - Ruch kierowany przez Cloudflare na serwer w Hiszpanii (`31.70.143.182`).
  - **Zakaz nadpisywania domen `.clonerd.com` w lokalnym `/etc/hosts`**.

<!-- docs:section validation -->
## Weryfikacja

1. Test rozwiązywania nazw DNS:
   ```bash
   dig +short app.clonerd.com
   ```
2. Test lokalnego pliku hosts:
   ```bash
   grep -E "clonerd" /etc/hosts
   ```

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Konflikt certyfikatów TLS przy mieszaniu środowisk lokalnych i produkcyjnych.
- **Mitygacja:** Ścisłe odseparowanie domen z końcówką `.local` od `.clonerd.com`.
- **Następny krok:** Zautomatyzowany audyt konfiguracji sieciowej w procesie startu panelu klastra.
