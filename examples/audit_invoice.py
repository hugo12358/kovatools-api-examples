#!/usr/bin/env python3
"""
Audit an invoice with KovaTools Studio StatementAudit API (zero dependencies).
Detects hidden line-item and VAT arithmetic discrepancies (sample hides a €0.20 VAT overcharge).

Usage:
  export KOVA_API_KEY="KOVA-PRO-..."   # Free trial key at https://kovatoolsstudio.com/rewards
  python3 examples/audit_invoice.py
"""
import json
import os
import sys
import urllib.request

API_KEY = os.environ.get("KOVA_API_KEY", "").strip()
if not API_KEY:
    print("Set KOVA_API_KEY first (get 30 free Pro credits at https://kovatoolsstudio.com/rewards)")
    sys.exit(1)

SAMPLE_INVOICE = """ACME CLOUD INFRA LTD.  Invoice #INV-2026-0891
Date: 08/12/2026  Due: Net 30  Currency: EUR
Bill To: Muller GmbH, Berlin, DE (VAT: DE123456789)
Description                  Qty   Unit Price    Amount
GPU Cluster Node (H200)        2     1,450.00   2,900.00
Egress Bandwidth Overage     350         0.08      28.00
Enterprise Support Plan        1       499.50     499.50
Loyalty Discount (-10%)                         -342.75
Subtotal after discount:                       3,084.75
VAT (19%):                                       586.30
TOTAL DUE:                                     3,671.05
"""

payload = json.dumps({
    "rawText": SAMPLE_INVOICE,
    "localeHint": "EU",
    "tier": "pro",
    "licenseKey": API_KEY,
}).encode("utf-8")

req = urllib.request.Request(
    "https://kovatoolsstudio.com/api/audit-invoice",
    data=payload,
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
    },
    method="POST",
)

with urllib.request.urlopen(req, timeout=120) as resp:
    result = json.loads(resp.read().decode("utf-8"))

audit = result.get("audit", {})
print("Status:", audit.get("status"))
print("Expected VAT:", audit.get("expectedTax"), "| Stated VAT:", audit.get("statedTax"), "| Variance:", audit.get("taxVariance"))
print("Expected Total:", audit.get("expectedTotal"), "| Stated Total:", audit.get("statedTotal"))
if audit.get("warnings"):
    print("Warnings:", audit["warnings"])
