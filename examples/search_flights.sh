#!/usr/bin/env bash
set -euo pipefail

ORIGIN="${1:-LON}"
DEST="${2:-BCN}"
DEP="${3:-2027-03-10}"
RET="${4:-2027-03-14}"

AUTH_ARGS=()
if [[ -n "${ROUTEANYDAY_API_KEY:-}" ]]; then
  AUTH_ARGS=(-H "Authorization: Bearer ${ROUTEANYDAY_API_KEY}")
fi

curl -sS -X POST "https://routeanyday.com/v1/flights/search" \
  -H "Content-Type: application/json" \
  "${AUTH_ARGS[@]}" \
  -d "{
    \"origin\": \"${ORIGIN}\",
    \"destination\": \"${DEST}\",
    \"departure_date\": \"${DEP}\",
    \"return_date\": \"${RET}\",
    \"passengers\": {\"adults\": 1},
    \"currency\": \"USD\",
    \"limit\": 5
  }" | python3 -m json.tool
