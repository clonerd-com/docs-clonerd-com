#!/usr/bin/env bash
set -Eeuo pipefail
# External TLS/DNS/ingress validation. No -k: certificate failures are deployment failures.
CHECKS=(
  'www.clonerd.com|/'
  'user.clonerd.com|/healthz'
  'app.clonerd.com|/healthz'
  'get.clonerd.com|/'
  'api.clonerd.com|/openapi.json'
  'mcp.clonerd.com|/openapi.json'
  'proxy.clonerd.com|/openapi.json'
  'host.clonerd.com|/openapi.json'
  'pay.clonerd.com|/openapi.json'
  'do.clonerd.com|/openapi.json'
  'status.clonerd.com|/status.json'
)
fail=0
printf '%-28s %-24s %s\n' DOMAIN PATH RESULT
for item in "${CHECKS[@]}"; do
  IFS='|' read -r domain path <<<"$item"
  code="$(curl -L -sS -o /tmp/clonerd-public-check -w '%{http_code}' --max-time 10 "https://${domain}${path}" || true)"
  case "$code" in
    2*) printf '%-28s %-24s OK (%s)\n' "$domain" "$path" "$code";;
    *) printf '%-28s %-24s FAIL (%s)\n' "$domain" "$path" "${code:-no-response}"; fail=1;;
  esac
done
exit "$fail"
