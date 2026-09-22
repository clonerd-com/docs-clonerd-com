#!/usr/bin/env bash
set -Eeuo pipefail
umask 077
HOST=''; IDENTITY=''; RUNTIME='podman'; ROOT='/opt/clonerd'; PORT='22'; TARGET=''
while [[ $# -gt 0 ]]; do case "$1" in
 --host) HOST="$2";shift 2;; --identity) IDENTITY="$2";shift 2;; --runtime) RUNTIME="$2";shift 2;; --remote-root) ROOT="$2";shift 2;; --release) TARGET="$2";shift 2;; --port) PORT="$2";shift 2;; *) echo "unknown option $1"; exit 2;; esac; done
[[ -n "$HOST" && -n "$TARGET" ]] || { echo 'Need --host and --release'; exit 2; }
SSH=(ssh -p "$PORT" -o BatchMode=yes -o StrictHostKeyChecking=yes); [[ -n "$IDENTITY" ]] && SSH+=( -i "$IDENTITY" )
"${SSH[@]}" "$HOST" bash -s -- "$ROOT" "$TARGET" "$RUNTIME" <<'REMOTE'
set -Eeuo pipefail
ROOT="$1"; TARGET="$2"; RUNTIME="$3"; DEST="$ROOT/releases/$TARGET"
[[ -d "$DEST" ]] || { echo "Release not found: $DEST" >&2; exit 50; }
[[ -f "$DEST/deploy/.env" ]] || { echo 'Release has no .env' >&2; exit 51; }
cd "$DEST/deploy"
if [[ "$RUNTIME" == podman ]]; then podman compose --env-file .env -f compose.yml up -d; else docker compose --env-file .env -f compose.yml up -d; fi
"$DEST/deploy/remote/deploy.sh" "$DEST" "$RUNTIME"
ln -sfn "$DEST" "$ROOT/current"
printf 'ROLLBACK_OK=%s\n' "$TARGET"
REMOTE
