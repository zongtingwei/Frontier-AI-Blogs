---
article_id: cd0416914af542e1cf1c
source_content_hash: 27600722551a876533ab251c64a9238848631889fe593f8265f48cd5a9a6977e
source_summary_hash: 19fa234d2aed685ed7ee822804164659d7184fe1b1b726e0962c1d80eae6b2f2
generated_at: '2026-12-19T06:35:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the newest, most cost-efficient model in our reasoning series, available
  in both ChatGPT and the API
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:20+00:00'
  input_hash: 6fe0cef2d7a06dc4ac96fb4a25262638c79bc7622585de2530cc19a0cbb87a9e
---

# OpenAI o3-mini

OpenAI released o3-mini in January 2025 as the most cost-efficient small model in its reasoning series, focused on science, math, and coding. It is the first small reasoning model to support function calling, Structured Outputs, and developer messages, offers low/medium/high reasoning effort levels, and does not support vision. Evaluations showed the medium setting approaching o1 on AIME, GPQA, and Codeforces; external testers preferred its answers over o1-mini 56% of the time, major errors dropped 39%, and responses were 24% faster (7.7s vs 10.16s average).

## Practical use

Provides launch-time performance data, reasoning-effort differences, API availability (tier 3-5 developers; Chat Completions, Assistants, Batch API), and the safety evaluation method (deliberative alignment), useful for comparing small reasoning models' capability and latency at the time.

## Evidence and limitations

Figures are official self-reported results from launch; the FrontierMath number was preliminary, and the SWE-bench Verified result used a fixed 477-problem subset. The blog notes o3-mini is now deprecated in the API, so access details reflect the January 2025 release state.

[Source](https://openai.com/index/openai-o3-mini)
