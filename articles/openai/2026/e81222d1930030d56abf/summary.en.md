---
article_id: e81222d1930030d56abf
source_content_hash: 7826ba1851c08fb632c22c666b3c90bd9ad1f25614ebed0120d6a292525bbbf1
source_summary_hash: 43ed720c0bed43d83d8140c6623af8c64686e58f8bdfa49aeb8361ecd0a02e55
generated_at: '2026-12-12T02:42:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: an agentic GPT‑6 Cyber workflow that found 146 Firefox bugs in about
  three weeks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:43:32+00:00'
  input_hash: 7e46502b5eebecbb386dce6c0720a88e1b6b9f85eabdd2b61bfea212a1f129a3
---

# How Mozilla used GPT-6 Cyber to find 146 Firefox bugs

Mozilla built an agentic workflow on the Codex SDK using Python wrappers, letting GPT-6 Cyber inspect Firefox code in virtual machines and validate bugs with Mozilla's own fuzzing tools, producing reproducible test cases and patch suggestions. In roughly three weeks of testing it found 146 bugs, 17 of them high severity, with a dual-agent verification gate to reduce false positives. Mozilla reports that in 2026 its security program found and fixed about 8x as many bugs as in 2025, and it fixed bugs reported by the OpenAI team before Pwn2Own 2026.

## Practical use

Shows how enterprises can embed a cyber model into existing security toolchains: target selection based on threat modeling and memory-safety risk factors, deterministic verification criteria, engineer review of patches, and iterative agent-instruction refinement via Bugzilla/Slack feedback—useful for designing automated vulnerability discovery pipelines.

## Evidence and limitations

The data comes from an OpenAI customer story and Mozilla self-reporting, reflecting a specific 2026 period; the 8x growth is attributed to the whole security program rather than a single model, and bug counts and false-positive rates lack independent audit. Pwn2Own results depend on multiple factors.

[Source](https://openai.com/business/customer-stories/mozilla-firefox-security)
