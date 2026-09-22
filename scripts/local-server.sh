#!/usr/bin/env sh
# Start/stop/restart/status for the local Clonerd backend on port 8790.
# Usage: scripts/local-server.sh [start|stop|restart|status]
set -eu
cd "$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
PORT=${CLONERD_PORT:-8790}
PY=.venv/bin/python
mkdir -p .dev-data
PIDFILE=.dev-data/local-$PORT.pid
LOG=.dev-data/local-$PORT.log

listener_pid(){ ss -tlnp 2>/dev/null | grep ":$PORT " | grep -o 'pid=[0-9]*' | head -1 | cut -d= -f2; }
is_ours(){ [ -n "$1" ] && [ -r "/proc/$1/cmdline" ] && tr '\0' ' ' <"/proc/$1/cmdline" | grep -q 'python.*-m server'; }
our_pid(){ pid=$(cat "$PIDFILE" 2>/dev/null || true); if is_ours "$pid"; then echo "$pid"; else pid=$(listener_pid); if is_ours "$pid"; then echo "$pid"; fi; fi; }

do_stop(){
 pid=$(our_pid || true)
 if [ -z "$pid" ]; then
  other=$(listener_pid || true)
  if [ -n "$other" ]; then echo "Port $PORT zajęty przez obcy proces (pid $other) — nie zatrzymuję."; else echo "Nic nie działa na porcie $PORT."; fi
  rm -f "$PIDFILE"; return 0
 fi
 kill "$pid" 2>/dev/null || true
 for _ in 1 2 3 4 5 6 7 8 9 10; do [ -d "/proc/$pid" ] || break; sleep 1; done
 [ -d "/proc/$pid" ] && kill -9 "$pid" 2>/dev/null || true
 rm -f "$PIDFILE"; echo "Zatrzymano pid $pid (port $PORT)."; echo "Uwaga: shell PWA może nadal działać z cache — otwórz http://127.0.0.1:$PORT/?sw=off przy działającym serwerze, aby wyrejestrować service workera."
}
do_start(){
 pid=$(our_pid || true)
 if [ -n "$pid" ]; then echo "Już działa: pid $pid, http://127.0.0.1:$PORT"; return 0; fi
 other=$(listener_pid || true)
 if [ -n "$other" ]; then echo "Port $PORT zajęty przez obcy proces (pid $other) — przerwano." >&2; return 1; fi
 nohup "$PY" -m server --host 127.0.0.1 --port "$PORT" >>"$LOG" 2>&1 &
 echo $! >"$PIDFILE"
 sleep 1
 if kill -0 "$(cat "$PIDFILE")" 2>/dev/null; then echo "Start: pid $(cat "$PIDFILE"), http://127.0.0.1:$PORT (log: $LOG)"; else echo "Start nieudany — zobacz $LOG" >&2; return 1; fi
}
do_status(){
 pid=$(our_pid || true)
 if [ -n "$pid" ]; then echo "Działa: pid $pid na http://127.0.0.1:$PORT"; else other=$(listener_pid || true); if [ -n "$other" ]; then echo "Port $PORT zajęty przez obcy proces (pid $other)."; else echo "Nie działa."; fi; fi
}

case "${1:-restart}" in
 start) do_start;;
 stop) do_stop;;
 restart) do_stop; do_start;;
 status) do_status;;
 *) echo "Użycie: $0 [start|stop|restart|status]" >&2; exit 2;;
esac
