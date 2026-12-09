#!/usr/bin/env bash
set -euo pipefail

# KovaTools Studio REST API Quickstart (cURL)
# Claim 30 free Pro credits (no signup, no card): https://kovatoolsstudio.com/rewards
# Interactive API docs: https://kovatoolsstudio.com/developers

if [ -z "${KOVA_API_KEY:-}" ]; then
  echo "Please export KOVA_API_KEY first (e.g. export KOVA_API_KEY='KOVA-PRO-...')"
  exit 1
fi

echo "1) Verifying license key balance..."
curl -sS -X POST "https://kovatoolsstudio.com/api/license/verify" \
  -H "Content-Type: application/json" \
  -d "{\"licenseKey\":\"${KOVA_API_KEY}\"}"
echo ""

echo "2) Converting MySQL DDL to PostgreSQL with pitfall detection..."
curl -sS -X POST "https://kovatoolsstudio.com/api/dev-tools" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${KOVA_API_KEY}" \
  -d "{
    \"action\": \"sql_convert\",
    \"sourceDialect\": \"mysql\",
    \"targetDialect\": \"postgresql\",
    \"input\": \"CREATE TABLE invoices (id INT AUTO_INCREMENT PRIMARY KEY, total DECIMAL(10,2), created_at DATETIME DEFAULT CURRENT_TIMESTAMP);\",
    \"tier\": \"pro\",
    \"licenseKey\": \"${KOVA_API_KEY}\"
  }"
echo ""
