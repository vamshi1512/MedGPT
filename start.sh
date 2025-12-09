#!/usr/bin/env bash
set -euo pipefail

# Launch backend and frontend together from a single terminal.

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_PORT="${PORT:-8000}"
FRONTEND_PORT="${FRONT_PORT:-5173}"
API_BASE="${VITE_API_BASE:-http://localhost:${BACKEND_PORT}}"
SECRET_KEY="${SECRET_KEY:-dev-secret}"
DEBUG="${DEBUG:-false}"

mkdir -p "${ROOT_DIR}/logs"

check_port() {
  local port="$1"
  if lsof -i :"${port}" >/dev/null 2>&1; then
    echo "Port ${port} is already in use. Stop the other process or set a different port."
    exit 1
  fi
}

check_port "${BACKEND_PORT}"
check_port "${FRONTEND_PORT}"

echo "Using backend port ${BACKEND_PORT}, frontend port ${FRONTEND_PORT}, API base ${API_BASE}"

pushd "${ROOT_DIR}/backend" >/dev/null
if [ ! -d .venv ]; then
  python3 -m venv .venv
  .venv/bin/pip install -r requirements.txt
fi

echo "Starting backend..."
(SECRET_KEY="${SECRET_KEY}" PORT="${BACKEND_PORT}" DEBUG="${DEBUG}" .venv/bin/python app.py > "${ROOT_DIR}/logs/backend.log" 2>&1) &
BACK_PID=$!
popd >/dev/null

pushd "${ROOT_DIR}/frontend" >/dev/null
if [ ! -d node_modules ]; then
  npm install
fi

echo "Starting frontend..."
(VITE_API_BASE="${API_BASE}" npm run dev -- --host 0.0.0.0 --port "${FRONTEND_PORT}" > "${ROOT_DIR}/logs/frontend.log" 2>&1) &
FRONT_PID=$!
popd >/dev/null

cleanup() {
  echo "Stopping servers..."
  kill "${BACK_PID}" "${FRONT_PID}" >/dev/null 2>&1 || true
}
trap cleanup EXIT

echo "Backend PID: ${BACK_PID} (log: ${ROOT_DIR}/logs/backend.log)"
echo "Frontend PID: ${FRONT_PID} (log: ${ROOT_DIR}/logs/frontend.log)"
echo "Open http://localhost:${FRONTEND_PORT}"
wait
