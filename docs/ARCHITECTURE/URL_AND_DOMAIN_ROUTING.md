# URL & Domain Routing Architecture

## Domain Projections Overview

Clonerd adopts a multi-domain modular projection model. Rather than serving all capabilities from a monolithic frontend, each functional boundary has a distinct host name and domain project:

| Domain | Local Development (`*.local`) | Project Repository | Responsibility |
|---|---|---|---|
| `www.clonerd.com` | `www.clonerd.com.local` | `www-clonerd-com` | Landing page, public product presentation |
| `app.clonerd.com` | `app.clonerd.com.local` | `app-clonerd-com` / `app` | Progressive Web App (PWA) workspace & twin control |
| `user.clonerd.com` | `user.clonerd.com.local` | `user-clonerd-com` | Identity, tenant management, user auth |
| `docs.clonerd.com` | `docs.clonerd.com.local` | `docs-clonerd-com` | Central documentation portal, guides, runbooks |
| `api.clonerd.com` | `api.clonerd.com.local` | `api-clonerd-com` / `api` | Unified REST / CQRS / gRPC-Web gateway |
| `status.clonerd.com` | `status.clonerd.com.local` | `status-clonerd-com` | System health and uptime metrics |
| `get.clonerd.com` | `get.clonerd.com.local` | `get-clonerd-com` | Release binaries and installer catalog |
| `download.clonerd.com` | `download.clonerd.com.local` | `download-clonerd-com` | Compatibility redirect to `get` / `sh` |
| `sh.clonerd.com` | `sh.clonerd.com.local` | `sh-clonerd-com` | One-liner curl shell bootstrap (`curl -sSL ... | bash`) |
| `proxy.clonerd.com` | `proxy.clonerd.com.local` | `proxy-clonerd-com` | AI token gateway & LiteLLM reverse proxy |
| `desktop.clonerd.com` | `desktop.clonerd.com.local` | `desktop-clonerd-com` | Remote digital twin desktop surface (noVNC/prepanel) |

## Local Development & LAN TLS Setup

To mirror cloud behavior identically during development:
1. All local domains use the `.clonerd.com.local` suffix and resolve to `127.0.0.1` via `/etc/hosts`.
2. A lightweight Caddy container (`clonerd-lan-caddy`) runs on host networking ports 80/443.
3. Caddy generates a self-signed local Root CA (`/data/caddy/pki/authorities/local/root.crt`) which is exported and installed into the host OS certificate store.
4. Browsers (Chromium, Firefox, Playwright) connect to HTTPS with valid local TLS certificates and zero security warnings.
