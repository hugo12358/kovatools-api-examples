# KovaTools Studio — Official V12 API & Remote MCP Examples

Zero-retention, deterministic-first compliance, tax, invoice, and developer APIs hosted in **Frankfurt, EU** (`RESULT_CACHE_TTL_SEC=0`, no file storage, no training).

- **Website**: https://kovatoolsstudio.com
- **14 Deterministic Advisory Packs**: https://kovatoolsstudio.com/advisory
- **Remote MCP Endpoint (12 tools, 11 keyless)**: `https://kovatoolsstudio.com/api/mcp`
- **MCP Discovery Manifest (`12.0.0`)**: https://kovatoolsstudio.com/.well-known/mcp.json
- **MIT Stdio MCP Bridge**: https://github.com/hugo12358/kovatools-mcp-server
- **Free Zero-Tracking Embed Widgets**: https://github.com/hugo12358/free-compliance-embed-widgets

### ▶ Watch the 37s Live Demo (Invoice PDF → Live-Formula Excel & 25ms VAT Audit)

[![Watch KovaTools Studio 37s Demo on YouTube](https://img.youtube.com/vi/iQrOHe85TG4/hqdefault.jpg)](https://www.youtube.com/watch?v=iQrOHe85TG4)

- **Live Invoice Audit Sample (No Login)**: https://kovatoolsstudio.com/invoice-auditor?autorun=sample&utm_source=github&utm_medium=readme&utm_campaign=api_examples

---

## 1. Quickstart: Keyless Deterministic Advisory Rules (cURL)

Run any of the **14 official-statute advisory packs** with zero API key and ~25ms deterministic evaluation:

```bash
# Singapore IRAS GST (9%), ACRA UEN & InvoiceNow 9-row rollout table
curl -s -X POST https://kovatoolsstudio.com/api/advisory/rules \
  -H "Content-Type: application/json" \
  -d '{"packId":"sg-tax-iras-gst","useSample":true}' | jq

# EU NIS2 (Art. 21/23/34) & DORA (Art. 28/30) Readiness
curl -s -X POST https://kovatoolsstudio.com/api/advisory/rules \
  -H "Content-Type: application/json" \
  -d '{"packId":"eu-nis2-dora-readiness","useSample":true}' | jq

# Australia ATO BAS (GST 1/11), ABN mod-89 & Payday Super (12%, 7 business days)
curl -s -X POST https://kovatoolsstudio.com/api/advisory/rules \
  -H "Content-Type: application/json" \
  -d '{"packId":"au-tax-ato-bas-super","useSample":true}' | jq

# Canada CRA T2125, $30k Small-Supplier Dual Test & 13-Province GST/HST (incl. NS 14%)
curl -s -X POST https://kovatoolsstudio.com/api/advisory/rules \
  -H "Content-Type: application/json" \
  -d '{"packId":"ca-tax-t2125-gst","useSample":true}' | jq
```

List all 14 live packs:

```bash
curl -s https://kovatoolsstudio.com/api/advisory/packs | jq ".packs[].id"
```

---

## 2. Remote MCP (JSON-RPC 2.0 over Streamable HTTP)

### List all 12 tools
```bash
curl -s -X POST https://kovatoolsstudio.com/api/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | jq ".result.tools[].name"
```

### Call `kova_run_advisory` via MCP
```bash
curl -s -X POST https://kovatoolsstudio.com/api/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"kova_run_advisory","arguments":{"packId":"us-tax-schedule-c","useSample":true}}}' | jq
```

### Claude Desktop / Cursor config (`mcp.json`)
```json
{
  "mcpServers": {
    "kovatools": {
      "type": "http",
      "url": "https://kovatoolsstudio.com/api/mcp"
    }
  }
}
```

---

## 3. Python Example (Zero Dependencies)

```python
import json, urllib.request

req = urllib.request.Request(
    "https://kovatoolsstudio.com/api/advisory/rules",
    data=json.dumps({"packId": "eu-nis2-dora-readiness", "useSample": True}).encode(),
    headers={"Content-Type": "application/json", "User-Agent": "kovatools-example/12.0"},
)
with urllib.request.urlopen(req, timeout=15) as resp:
    result = json.loads(resp.read().decode())
print("Readiness score:", result["readinessScore"])
for f in result["findings"]:
    print(f"[{f['severity']}] {f['ruleId']}: {f['title']}")
```

---

## 4. Node.js Example (Built-in `fetch`)

```javascript
const res = await fetch("https://kovatoolsstudio.com/api/advisory/rules", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ packId: "au-tax-ato-bas-super", useSample: true }),
});
const data = await res.json();
console.log({ readinessScore: data.readinessScore, findings: data.findings.length });
```

---

## Pricing & Promo

- **Free Tier (`$0`, no login)**: All 11 deterministic keyless MCP tools, browser-local tools (LocalPDF, CSV Cleaner, EquityOps EU Pay Transparency), and Stage-1 deterministic advisory audits.
- **Transparent One-Time Packs (No Subscription)**: Single-document runs & 11 of 12 MCP tools are free with no API key; unlock 30 Pro batch runs for **$1.99**, 100 Pro batch runs for **$4.90**, or a **7-Day Ultra Sprint Pass ($9.90)** with Claude cross-checks & Vision OCR at https://kovatoolsstudio.com/pricing.
- **Optional One-Time Packs (no forced subscription)**: Starter `$1.99` · Pro Batch `$4.90` · 7-Day Ultra Sprint `$9.90` · Ultra Monthly `$12.90`.

*Note: Advisory packs provide deterministic preparation and compliance-readiness checks — not licensed legal, tax, or accounting advice.*
