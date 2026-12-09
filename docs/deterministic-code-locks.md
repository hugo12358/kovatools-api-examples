# Why LLMs Quietly Break Excel Formulas and SRT Timestamps — And How We Fixed It with Deterministic Code Locks

If you have ever pasted a 500-line `.srt` subtitle file, a nested `i18n` JSON file, or a financial `.xlsx` spreadsheet into a general-purpose LLM, you have probably seen the same silent failures:

1. **Timestamp drift**: After cue 300, the model merges two subtitle lines or shifts milliseconds, desyncing the rest of the video.
2. **Broken Excel formulas**: `=SUM(D2:D40)` gets translated, rewritten as a hardcoded number, or corrupted when the XML `sharedStrings` and inline `t="str"` cells are not separated cleanly.
3. **Confident arithmetic mistakes on invoices**: OCR + LLM extracts every line item cleanly, then blindly copies a vendor's wrong VAT subtotal without catching a €0.20 overcharge.

When building **[KovaTools Studio](https://kovatoolsstudio.com)** (a suite of 11 zero-retention, no-login document, data, and developer tools hosted in Frankfurt, Germany), we adopted one strict engineering rule:

> **Code checks, the model reads.**

## 1. Locking Structure Before Inference

Instead of handing raw files to an LLM and hoping for valid output, deterministic TypeScript parsers strip and lock every structural token first:

- **SRT / VTT / ASS** (`https://kovatoolsstudio.com/srt-translator`): Every cue index, millisecond timecode, and inline formatting tag stays in memory; only indexed dialogue payloads go to the model, guaranteeing 1:1 cue parity.
- **Excel (`.xlsx`), Word (`.docx`), PowerPoint (`.pptx`), EPUB, JSON/YAML/PO**: XML formula nodes (`<f>`), JSON keys, printf/ICU placeholders, and styling markup are locked in code and verified after translation.
- **PDF Invoices & Bank Statements** (`https://kovatoolsstudio.com/invoice-auditor`): The model extracts structured line items, then deterministic code recomputes every quantity × unit price, discount, and VAT rate — automatically flagging hidden discrepancies (our built-in sample hides a €0.20 VAT overcharge so you can test it in one click) and exporting a 2-sheet `.xlsx` + UTF-8 BOM `.csv`.

## 2. 100% Browser-Local Privacy Where AI Is Not Needed

Not every document workflow needs a server round-trip:

- **LocalPDF** (`https://kovatoolsstudio.com/pdf-tools`): Merge, split, rotate, watermark, and redact PDFs using `pdf-lib` entirely inside the browser — zero bytes uploaded.
- **DataStudio** (`https://kovatoolsstudio.com/data-studio`): Clean, deduplicate, and chart up to 100,000-row CSV/XLSX files locally in the browser, with optional AI insights.
- **MediaKit** (`https://kovatoolsstudio.com/media-tools`): Batch image compression/WebP conversion, SVG minification, and QR generation locally.

## 3. REST API, Runnable Examples & AI-Readable Spec

- **Interactive Playground & Docs**: https://kovatoolsstudio.com/developers
- **Open-Source API Examples (cURL / Python / Node.js)**: https://github.com/hugo12358/kovatools-api-examples
- **Machine-Readable Spec (`llms.txt`)**: https://kovatoolsstudio.com/llms.txt

## 4. Try It Free (Zero Login, Zero Retention)

All single-file AI tools and all browser-local tools are free with no account required. During Early Access, you can claim **30 free Pro batch credits** (no signup, no credit card) at https://kovatoolsstudio.com/rewards — and redeem promo code **`EARLYFREE`** for an extra **+30 Pro credits**.
