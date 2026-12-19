---
article_id: 73461b3e97af0d93277a
source_content_hash: 6a18823f25d59890792771e342fe06534165ad6ef00fa7106b354653706ea77c
source_summary_hash: e6e416daf22ebbabb7c77200029f4f639e34d4ded1029982b20c8f0aab610cbc
generated_at: '2026-12-19T06:34:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reducing API prices for Sol and Luna by 50% compared with their GPT‑5.6
  promotional pricing
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:05+00:00'
  input_hash: ea69d909b48d4e9c9d1f12d9399386a8b78f7ebb46dd39bf6a987876cef0af4d
---

# Introducing GPT-6 Sol and Luna

OpenAI releases GPT-6 Sol and Luna, two new models trained with methods similar to GPT-6 Astra, priced 50% below GPT-5.6 promotional API pricing (Sol: $2 input/$10 output; Luna: $0.10 input/$0.50 output per million tokens). Company-reported benchmarks show GPT-6 Sol (xhigh) scoring 33.2% on AutomationBench versus Claude Opus 5 (max) at 26.9% at 9% of the cost, Sol at 68.8% and Luna at 66.6% on DeepSWE v1.1, and Sol (xhigh) at 60.5% on OSWorld 2.0 offline. In internal factuality evaluations Sol's error rate is roughly half the previous generation's, and Luna at higher effort matches GPT-5.6 Sol at about 1% of the cost; prompt caching improvements add a 90% discount on cached input reads plus monitoring dashboards, effort/tool controls for cache retention, and explicit breakpoints. The models are available from launch to Plus, Pro, Business, Enterprise, and Edu users in ChatGPT Work and Codex, Luna is available to Free and Go users in the desktop app, and the API names are gpt-6-sol and gpt-6-luna.

## Practical use

Helps developers choose models along the cost-intelligence curve: Sol/Luna for everyday and large-scale tasks, Astra for complex projects. The caching optimization guidance and diagnostic tools can reduce real costs for long conversations and agent applications.

## Evidence and limitations

Benchmark data comes from OpenAI's own research environments or API results, with competitor scores taken from public reports and some Claude Fable 5.1 costs not counted against Opus 5 fallback fees. The factuality evaluation is based on atypical user-flagged conversations, alignment evaluations target hard scenarios, and evaluation outputs may differ from production ChatGPT due to system prompts and tooling.

[Source](https://openai.com/index/introducing-gpt-6-sol-and-luna)
