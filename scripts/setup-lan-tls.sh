#!/usr/bin/env bash
# ==============================================================================
# Clonerd LAN TLS Setup & Generator for *.clonerd.com.local
# Automates Caddy 'tls internal', DNS hosts mapping, and Root CA export.
# ==============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
LAN_DIR="$APP_DIR/deploy/lan"
mkdir -p "$LAN_DIR"

# 1. Detect LAN IP
LAN_IP=$(ip route get 1.1.1.1 2>/dev/null | grep -oP 'src \K\S+' || hostname -I | awk '{print $1}')
HTTPS_PORT=${HTTPS_PORT:-8443}
HTTP_PORT=${HTTP_PORT:-8080}

echo "======================================================================"
echo "🔒 Clonerd LAN TLS Generator (Metoda 1: *.clonerd.com.local)"
echo "======================================================================"
echo "Wykryty adres IP w sieci LAN: $LAN_IP"
echo "Port HTTPS (TLS):             $HTTPS_PORT"
echo "Port HTTP:                    $HTTP_PORT"
echo "======================================================================"

# 2. Generate Caddyfile.local
CADDYFILE="$LAN_DIR/Caddyfile.local"
cat > "$CADDYFILE" <<EOF
{
    http_port  $HTTP_PORT
    https_port $HTTPS_PORT
}

get.clonerd.com.local:$HTTPS_PORT {
    tls internal
    reverse_proxy 127.0.0.1:8891
}

app.clonerd.com.local:$HTTPS_PORT {
    tls internal
    reverse_proxy 127.0.0.1:8790
}

user.clonerd.com.local:$HTTPS_PORT {
    tls internal
    reverse_proxy 127.0.0.1:8891
}

api.clonerd.com.local:$HTTPS_PORT {
    tls internal
    reverse_proxy 127.0.0.1:8795
}

mcp.clonerd.com.local:$HTTPS_PORT, proxy.clonerd.com.local:$HTTPS_PORT, host.clonerd.com.local:$HTTPS_PORT, pay.clonerd.com.local:$HTTPS_PORT, do.clonerd.com.local:$HTTPS_PORT {
    tls internal
    reverse_proxy 127.0.0.1:8795
}

desktop.clonerd.com.local:$HTTPS_PORT {
    tls internal
    reverse_proxy 127.0.0.1:6084
    header Referrer-Policy "no-referrer"
}
EOF

echo "✓ Wygenerowano konfigurację: $CADDYFILE"

# 3. Print /etc/hosts & DNS Instructions
echo ""
echo "----------------------------------------------------------------------"
echo "1. Dodaj wpis do /etc/hosts (lub na routerze / Pi-hole):"
echo "----------------------------------------------------------------------"
echo "$LAN_IP  www.clonerd.com.local user.clonerd.com.local app.clonerd.com.local status.clonerd.com.local get.clonerd.com.local download.clonerd.com.local sh.clonerd.com.local api.clonerd.com.local mcp.clonerd.com.local proxy.clonerd.com.local host.clonerd.com.local pay.clonerd.com.local do.clonerd.com.local desktop.clonerd.com.local"
echo ""

# 4. Docker / Podman launch command
echo "----------------------------------------------------------------------"
echo "2. Uruchomienie Caddy jako kontener (TLS Internal):"
echo "----------------------------------------------------------------------"
echo "docker run -d --name clonerd-lan-caddy \\"
echo "  --network host \\"
echo "  -v $CADDYFILE:/etc/caddy/Caddyfile:ro \\"
echo "  -v clonerd_lan_caddy_data:/data \\"
echo "  caddy:2-alpine"
echo ""
echo "Wycofanie / pobranie certyfikatu Root CA dla klientów (laptopy/telefony):"
echo "docker cp clonerd-lan-caddy:/data/caddy/pki/authorities/local/root.crt $LAN_DIR/caddy-root-ca.crt"
echo ""

# 5. CLI Connector command
echo "----------------------------------------------------------------------"
echo "3. Rejestracja powłoki CLI na maszynie roboczej:"
echo "----------------------------------------------------------------------"
echo "clonerd device link --url https://app.clonerd.com.local:$HTTPS_PORT"
echo "======================================================================"
