# KovaTools Studio — Public API Examples & Integration Guide

[![Website](https://img.shields.io/badge/Website-kovatoolsstudio.com-4f46e5)](https://kovatoolsstudio.com)
[![REST API Docs](https://img.shields.io/badge/API_Playground-%2Fdevelopers-10b981)](https://kovatoolsstudio.com/developers)
[![LLMs.txt](https://img.shields.io/badge/GEO-%2Fllms.txt-0ea5e9)](https://kovatoolsstudio.com/llms.txt)
[![License: MIT](https://img.shields.io/badge/License-MIT-slate.svg)](LICENSE)

Official runnable examples (**cURL**, **Node.js**, **Python**) for **[KovaTools Studio](https://kovatoolsstudio.com)** — a zero-retention, no-login suite of **20 browser-local and private-GPU AI suites + 14 Official-Statute Local-Law Advisory Packs (`/advisory`) + 12 Stateless Remote MCP Tools (`/api/mcp`, v12.0.0)** for invoices, documents, spreadsheets, subtitles, contracts, resumes, CSV datasets, media, and developer workflows.

> **Design Principle: Code checks, the model reads.**
> Deterministic parsers lock Excel `.xlsx` formulas, SRT/VTT millisecond timecodes, and JSON/YAML/PO i18n keys before LLM inference, and mathematically recompute invoice line items & VAT subtotals to catch hidden billing discrepancies.

---

## Live Web Tools (No Signup Required)

| # | Tool | Direct URL | Processing Model | Key Deterministic Guarantee |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **StatementAudit** | [kovatoolsstudio.com/invoice-auditor](https://kovatoolsstudio.com/invoice-auditor) | Private EU GPU · Zero Retention | Recomputes qty × price, discounts & VAT math; exports 2-sheet `.xlsx` & UTF-8 BOM `.csv`; validates XRechnung / ZUGFeRD / Factur-X |
| 2 | **StructLingo** | [kovatoolsstudio.com/srt-translator](https://kovatoolsstudio.com/srt-translator) | Private EU GPU · Zero Retention | Locks SRT/VTT timecodes, JSON/YAML/PO keys, EPUB markup & Excel `.xlsx` formulas in code |
| 3 | **LocalPDF** | [kovatoolsstudio.com/pdf-tools](https://kovatoolsstudio.com/pdf-tools) | **100% Browser-Local (0 bytes uploaded)** | Merge, split, rotate, watermark & redact PDFs locally via `pdf-lib` |
| 4 | **DataStudio** | [kovatoolsstudio.com/data-studio](https://kovatoolsstudio.com/data-studio) | **Browser-Local (100k rows)** + Optional AI | Deduplicate/clean CSV & Excel locally, render SVG/PNG charts, optional 1M-context SQL/Excel insights |
| 5 | **MediaKit** | [kovatoolsstudio.com/media-tools](https://kovatoolsstudio.com/media-tools) | **Browser-Local** + Optional OCR | Batch image compress/WebP ZIP, SVG minify, URL/Wi-Fi/vCard/SEPA QR codes, table/LaTeX OCR |
| 6 | **DevMigrate** | [kovatoolsstudio.com/dev-tools](https://kovatoolsstudio.com/dev-tools) | Local + Private GPU | SQL dialect migration (Oracle/MySQL/MSSQL → Postgres/BigQuery/ClickHouse), OWASP/CWE audit, 50k-line log/HAR PII redactor, OpenAPI → MCP |
| 7 | **ClauseAudit** | [kovatoolsstudio.com/contract-auditor](https://kovatoolsstudio.com/contract-auditor) | Private EU GPU · Zero Retention | Role-based contract red-flag scanner, fallback wording suggestions & V1 vs V2 PDF/DOCX diff |
| 8 | **ATSDiff** | [kovatoolsstudio.com/resume-auditor](https://kovatoolsstudio.com/resume-auditor) | Private EU GPU · Zero Retention | Plain-text ATS parser inspection, JD keyword coverage, truthful STAR bullet rewrites & clean `.docx` export |
| 9 | **SellerAI** | [kovatoolsstudio.com/seller-tools](https://kovatoolsstudio.com/seller-tools) | Private EU GPU · Zero Retention | 5,000-row CSV review pain-point miner, catalog SEO bulk rewriter, Technical SEO/GEO 0–100 auditor & store policy generator |
| 10 | **Paper2Anki** | [kovatoolsstudio.com/study-tools](https://kovatoolsstudio.com/study-tools) | Private EU GPU · Zero Retention | PDF/EPUB → Anki TSV flashcards, quiz CSV, Mermaid mindmap & multi-paper literature matrix |
| 11 | **TaxGPU Calc & FormulaLab** | [kovatoolsstudio.com/calculators](https://kovatoolsstudio.com/calculators) | **100% Browser-Local** | Live Excel formula sandbox, EU/UK/JP VAT & FX, Amazon/Shopify/TikTok fees, Mortgage/FIRE & GPU vs LLM API TCO |

- **Interactive API Portal & Playground**: [kovatoolsstudio.com/developers](https://kovatoolsstudio.com/developers)
- **AI Discovery Spec (`llms.txt`)**: [kovatoolsstudio.com/llms.txt](https://kovatoolsstudio.com/llms.txt) · [llms-full.txt](https://kovatoolsstudio.com/llms-full.txt)
- **Multilingual Hubs**: [Deutsch](https://kovatoolsstudio.com/lang/de) · [日本語](https://kovatoolsstudio.com/lang/ja) · [Español](https://kovatoolsstudio.com/lang/es) · [Français](https://kovatoolsstudio.com/lang/fr) · [Português (BR)](https://kovatoolsstudio.com/lang/pt-br)

---


---

## NEW in V12 — 14 Local-Law Advisory Packs & 12 Keyless Remote MCP Tools

- **Advisory Hub (14 Packs across US, CA, AU, SG, JP, EU, DE, UK)**: [kovatoolsstudio.com/advisory](https://kovatoolsstudio.com/advisory)
  - Instant 25ms Stage-1 deterministic audit (`POST /api/advisory/rules`) + optional AI executive memo (`POST /api/advisory/run`) + live-formula `.xlsx` & `.docx` deliverables.
  - Try instant 25ms sample audits (no login): [US Schedule C 2026](https://kovatoolsstudio.com/advisory/us-tax-schedule-c?autorun=sample) · [US Hospital Bill EOB](https://kovatoolsstudio.com/advisory/us-medbill-dispute?autorun=sample) · [EU/DE EN 16931 XRechnung](https://kovatoolsstudio.com/advisory/eu-de-vat-xrechnung?autorun=sample) · [Japan Reiwa 8 Invoice](https://kovatoolsstudio.com/advisory/jp-tax-invoice-reiwa8?autorun=sample)
- **Stateless Remote MCP Endpoint (`v12.0.0`, 11/12 tools keyless)**: `https://kovatoolsstudio.com/api/mcp` — see [kovatools-mcp-server](https://github.com/hugo12358/kovatools-mcp-server)
- **Launch Promo Pricing**: Free `$0` (DeepSeek Pro unlocked during Launch Access) · One-time Starter Pack `$1.99` · Pro Batch `$4.90` · 7-Day Ultra Sprint Pass `$9.90` (Claude red-team + Gemini Vision OCR, no auto-renew) · API Builder `$29/mo` · Team & Agency `$59/mo` → [kovatoolsstudio.com/pricing](https://kovatoolsstudio.com/pricing)

## Quick Start (REST API)

1. Grab a free Pro trial License Key (no signup, no credit card) at **[kovatoolsstudio.com/rewards](https://kovatoolsstudio.com/rewards)** (Early Access promo code **`EARLYFREE`** adds **+30 extra Pro credits**).
2. Export your key:
   ```bash
   export KOVA_API_KEY="KOVA-PRO-XXXX-XXXX-XXXX"
   ```
3. Run any example below:
   - **cURL**: `bash examples/curl_quickstart.sh`
   - **Python 3** (stdlib only, zero dependencies): `python3 examples/audit_invoice.py`
   - **Node.js 20+** (built-in `fetch`, zero dependencies): `node examples/translate_srt.mjs`

---

## Privacy & Zero Retention

- **Browser-local tools** (`/pdf-tools`, `/media-tools`, `/data-studio` cleaner, `/calculators`) execute 100% inside the browser — zero bytes uploaded.
- **AI endpoints** run on a private overseas GPU cluster hosted behind Frankfurt, Germany infrastructure with strict zero retention (`RESULT_CACHE_TTL_SEC=0`): files are processed in memory and never stored or used for third-party model training.
- **Pricing**: Single-file AI & all browser-local tools are free ($0, no login). Optional one-time non-expiring packs start at **$4.90** (Starter, 30 Pro credits) and **$9.90** (Pro Batch, 100 Pro credits), plus optional **$19/mo** Ultra.

---

## License

Example scripts and documentation in this repository are licensed under the [MIT License](LICENSE).

## Engineering Architecture Notes

- **Engineering Deep-Dive**: [Why LLMs Quietly Break Excel Formulas and SRT Timestamps — Deterministic Code Locks](./docs/deterministic-code-locks.md) ([Gist mirror](https://gist.github.com/hugo12358/9cfd36e47863b261a65e3980b7e3d2fc))
- **DEV Community Article**: [Why LLMs Quietly Break Excel Formulas and SRT Timestamps](https://dev.to/hugo12358/why-llms-quietly-break-excel-formulas-and-srt-timestamps-and-how-we-fixed-it-with-deterministic-1f0c)
- **日本語ガイド (Japanese)**: [docs/ja-overview.md](./docs/ja-overview.md) ([Gist](https://gist.github.com/hugo12358/c3d57302d098462d82f387c5d6b542c3))
- **Deutsch (German)**: [docs/de-overview.md](./docs/de-overview.md)
