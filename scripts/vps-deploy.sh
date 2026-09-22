#!/usr/bin/env bash
set -Eeuo pipefail
umask 077
HOST=''; IDENTITY=''; ENV_FILE=''; RUNTIME='podman'; REMOTE_ROOT='/opt/clonerd'; PORT='22'; KEEP='3'; RELEASE=''
usage(){ cat <<EOF
Usage: $0 --host user@vps [--identity ~/.ssh/id_ed25519] [--env-file deploy/.env] [--runtime podman|docker] [--remote-root /opt/clonerd] [--release 0.7.0] [--port 22]

Installs or updates Clonerd over SSH. The remote deploy refuses to create production secrets.
The local .env is uploaded separately with mode 0600 and is never packed into the release archive.
EOF
}
while [[ $# -gt 0 ]]; do case "$1" in
  --host) HOST="$2"; shift 2;; --identity) IDENTITY="$2"; shift 2;; --env-file) ENV_FILE="$2"; shift 2;;
  --runtime) RUNTIME="$2"; shift 2;; --remote-root) REMOTE_ROOT="$2"; shift 2;; --release) RELEASE="$2"; shift 2;; --port) PORT="$2"; shift 2;; --keep) KEEP="$2"; shift 2;;
  -h|--help) usage; exit 0;; *) echo "Unknown option: $1" >&2; usage; exit 2;; esac; done
[[ -n "$HOST" ]] || { usage; exit 2; }
[[ "$RUNTIME" =~ ^(podman|docker)$ ]] || { echo 'runtime must be podman or docker' >&2; exit 2; }
[[ -z "$ENV_FILE" || -f "$ENV_FILE" ]] || { echo "env file not found: $ENV_FILE" >&2; exit 2; }
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
[[ -n "$RELEASE" ]] || RELEASE="$(python3 - <<'PY'
import re
from pathlib import Path
s=Path('server/app.py').read_text(); print(re.search(r"version='([^']+)'",s).group(1))
PY
)"
SSH=(ssh -p "$PORT" -o BatchMode=yes -o StrictHostKeyChecking=yes); SCP=(scp -P "$PORT" -o BatchMode=yes -o StrictHostKeyChecking=yes)
[[ -n "$IDENTITY" ]] && { SSH+=( -i "$IDENTITY" ); SCP+=( -i "$IDENTITY" ); }
"${SSH[@]}" "$HOST" 'printf SSH_OK\\n' >/dev/null
TMP="/tmp/clonerd-${RELEASE}-$$.tar.gz"
tmp_env="/tmp/clonerd-env-$$"
cleanup(){ rm -f "$TMP"; }
trap cleanup EXIT
# Archive source only; never include runtime state, env, git, caches or nested release ZIPs.
tar -czf "$TMP" --exclude='./.git' --exclude='./.venv' --exclude='./deploy/.env' --exclude='*.sqlite3' --exclude='*/__pycache__' --exclude='./artifacts' --exclude='./deploy/get/releases/*.zip' --exclude='./deploy/get/releases/*.tar.gz' -C "$ROOT" .
"${SCP[@]}" "$TMP" "$HOST:$TMP"
if [[ -n "$ENV_FILE" ]]; then "${SCP[@]}" "$ENV_FILE" "$HOST:$tmp_env"; fi
"${SSH[@]}" "$HOST" bash -s -- "$REMOTE_ROOT" "$RELEASE" "$RUNTIME" "$TMP" "$tmp_env" "$KEEP" <<'REMOTE'
set -Eeuo pipefail
umask 077
ROOT="$1"; RELEASE="$2"; RUNTIME="$3"; ARCHIVE="$4"; ENV_TMP="$5"; KEEP="$6"
install -d -m 700 "$ROOT/releases"
DEST="$ROOT/releases/$RELEASE"
if [[ -e "$DEST" ]]; then echo "release already exists: $DEST" >&2; exit 40; fi
mkdir -p "$DEST"
tar -xzf "$ARCHIVE" -C "$DEST"
if [[ -f "$ENV_TMP" ]]; then install -m 600 "$ENV_TMP" "$DEST/deploy/.env"; elif [[ -f "$ROOT/current/deploy/.env" ]]; then install -m 600 "$ROOT/current/deploy/.env" "$DEST/deploy/.env"; else echo 'No production .env supplied and no previous .env exists' >&2; exit 41; fi
rm -f "$ARCHIVE" "$ENV_TMP"
PREV="$(readlink -f "$ROOT/current" 2>/dev/null || true)"
if [[ -n "$PREV" && -f "$PREV/deploy/.env" && ! -f "$DEST/deploy/.env" ]]; then install -m 600 "$PREV/deploy/.env" "$DEST/deploy/.env"; fi
set +e
if [[ "$RUNTIME" == podman ]]; then
  "$DEST/deploy/remote/deploy.sh" "$DEST" podman
else
  "$DEST/deploy/remote/deploy.sh" "$DEST" docker
fi
RC=$?
set -e
if [[ "$RC" -ne 0 ]]; then
  echo "New release failed validation (rc=$RC)." >&2
  if [[ -n "$PREV" && -d "$PREV" ]]; then
    echo "Attempting automatic rollback to $(basename "$PREV")..." >&2
    "$PREV/deploy/remote/deploy.sh" "$PREV" "$RUNTIME" || { echo 'Automatic rollback failed; inspect VPS before retrying.' >&2; exit 49; }
    ln -sfn "$PREV" "$ROOT/current"
  fi
  exit "$RC"
fi
ln -sfn "$DEST" "$ROOT/current"
printf 'CURRENT=%s\nPREVIOUS=%s\n' "$DEST" "$PREV"
mapfile -t OLD < <(ls -1dt "$ROOT/releases"/* 2>/dev/null | tail -n +$((KEEP+1)))
((${#OLD[@]}==0)) || rm -rf -- "${OLD[@]}"
REMOTE
printf 'Clonerd %s deployed to %s on %s\n' "$RELEASE" "$REMOTE_ROOT" "$HOST"
