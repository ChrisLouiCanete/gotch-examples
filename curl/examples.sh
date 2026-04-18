#!/bin/bash
# Gotch API curl examples
# Set your API key: export GOTCH_API_KEY=gotch_live_xxx

BASE="https://api.gotch.dev/v1"
AUTH="Authorization: Bearer $GOTCH_API_KEY"

echo "=== Create Task ==="
curl -s -X POST "$BASE/tasks" \
  -H "$AUTH" -H "Content-Type: application/json" \
  -d '{"prompt": "Pick up package from UPS on Van Ness", "budget_usd": 40}' | python3 -m json.tool

echo -e "\n=== List Tasks ==="
curl -s "$BASE/tasks" -H "$AUTH" | python3 -m json.tool

echo -e "\n=== Search Workers ==="
curl -s "$BASE/search/hustlers?location=San+Francisco&limit=5" -H "$AUTH" | python3 -m json.tool

echo -e "\n=== Check Payment Methods ==="
curl -s "$BASE/payment-methods" -H "$AUTH" | python3 -m json.tool

echo -e "\n=== API Status ==="
curl -s "$BASE/status" | python3 -m json.tool
