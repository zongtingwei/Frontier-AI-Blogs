---
article_id: f15dd60b157bad56b46c
source_content_hash: c901ff5f1505a72fa2fc76f0497eb8e105c1fbac4721e9c5a5db2eeccad724d3
source_summary_hash: 5ef9996d284a8b65f61209af4bbba55c1567043fc477f99ad9275705d1c24add
generated_at: '2026-12-12T02:42:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: On Qwen3-8B, the improved NLA beats the original recipe on most of
  our evals.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:43:34+00:00'
  input_hash: 9aac3616383a2fa7e9793b2ba00304dd1c73d79aa5f65a1f275c0a268105b9cc
---

# Circuits Updates – December 2026

Anthropic's interpretability team describes improvements to natural language autoencoders (NLAs): new methods read activations from multiple layers and pool context with a learned attention layer, making explanations more sensitive to text details; the team reports reduced confabulation in internal use. They also built higher-quality audit-task-based evals testing whether NLAs can reveal latent knowledge, detect when a model has been misled by its prompt, and find fabricated content. On Qwen3-8B, the improved NLA beats the original recipe on most evals, and they find RL returns diminish sharply after about 100 steps.

## Practical use

Offers NLA researchers two concrete improvements adopted internally (multi-layer activation reading, attention-based context pooling) plus a reusable audit-style eval approach, with links to papers, a long LessWrong writeup, and code for reproduction.

## Evidence and limitations

The authors state these are preliminary lab-share results, not a mature paper; improvements were only evaluated on Qwen3-8B, the RL-diminishing-returns conclusion comes from their own evals, and the reduced-confabulation claim is internal team experience without quantitative data.

[Source](https://transformer-circuits.pub/2026/december-update/index.html)
