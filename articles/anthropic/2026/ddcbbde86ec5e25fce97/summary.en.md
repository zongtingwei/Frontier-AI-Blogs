---
article_id: ddcbbde86ec5e25fce97
source_content_hash: a7bc1bee966d562d0130d8db9d38c24309e0ca3106cd55e9d4c181590d929b22
source_summary_hash: 70430ed087d8a85c77ed7298620105fcf476db1aa8436a6714ba7e01c93c0347
generated_at: '2026-12-04T12:17:05+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Any application still calling it needs a different model ID
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:05+00:00'
  input_hash: b7973f9061ac5bac65ce095ee49f98d5f47347353063f6c7ada20371ad619e92
---

# Claude Opus 4.1 retirement and model migration requirements

The changelog states that Claude Opus 4.1 had been retired and that requests to claude-opus-4-1-20250805 on the Claude API would return an error. Applications still using that model ID had to switch models, with Claude Opus 5 recommended; researchers could request continued access through the External Researcher Access Program.

## Practical use

It helps maintainers identify the obsolete model ID, plan a migration, and find the application route available to researchers who need continued access.

## Evidence and limitations

The changelog does not explain the retirement, detail the error response, or list other alternatives, and research access requires an application rather than being retained automatically.

[Source](https://claude.com/changelog/claude-opus-4-1-retired)
