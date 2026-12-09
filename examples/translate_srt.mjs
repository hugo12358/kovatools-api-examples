#!/usr/bin/env node
/**
 * Translate an SRT subtitle file with deterministic timestamp locking via KovaTools Studio API.
 * Node.js 20+ (zero external dependencies).
 *
 * Usage:
 *   export KOVA_API_KEY="KOVA-PRO-..."   # Free trial key at https://kovatoolsstudio.com/rewards
 *   node examples/translate_srt.mjs
 */

const API_KEY = (process.env.KOVA_API_KEY || "").trim();
if (!API_KEY) {
  console.error("Set KOVA_API_KEY first (get 30 free Pro credits at https://kovatoolsstudio.com/rewards)");
  process.exit(1);
}

const SAMPLE_SRT = `1
00:00:01,200 --> 00:00:04,500
Every timestamp in this file is locked in code before translation.

2
00:00:04,800 --> 00:00:08,150
<i>Even inline HTML styling tags survive intact.</i>
`;

const res = await fetch("https://kovatoolsstudio.com/api/translate-srt", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    Authorization: `Bearer ${API_KEY}`,
  },
  body: JSON.stringify({
    mode: "srt",
    content: SAMPLE_SRT,
    targetLang: "Japanese",
    tier: "pro",
    licenseKey: API_KEY,
  }),
});

if (!res.ok) {
  console.error("HTTP", res.status, await res.text());
  process.exit(1);
}

const data = await res.json();
console.log("=== Translated SRT (timestamps locked) ===\n");
console.log(data.translated || data.output || JSON.stringify(data, null, 2));
