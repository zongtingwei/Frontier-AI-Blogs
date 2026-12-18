---
article_id: 40010aa33c6bb36164e2
source_content_hash: c23dea066e8599e72e9738bb7eba44791b34ef0f6f5418d96104f89589c762c2
source_summary_hash: 3055bd4357fe5975030f702534ec278520a715a597bdec78f551640446eb6824
generated_at: '2026-12-18T01:59:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we try to learn about and address our models' limitations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:32+00:00'
  input_hash: daaf338e0aef5624d8473e5bdb8fb1a9a94e8e21503c4963808a08537601165b
---

# Lessons learned on language model safety and misuse

OpenAI shares two years of safety lessons from deploying GPT-3, Codex, and InstructGPT via API. Misuse actually detected (e.g., spam promoting suspicious medical products, racist roleplay) differed from initially anticipated risks like influence operations. Academic benchmarks poorly reflect real safety risks, so OpenAI built toxicity evaluation metrics and internal classifiers for sexual content, hate speech, and violence, used to filter pretraining data; deployment strategies included pre-launch risk analysis, red teaming, starting with small-scale users, use-case review, and post-incident retrospectives.

## Practical use

Helps AI developers understand the iterative safety approach of API-based deployment, the real forms of misuse encountered, and specific limitations of existing evaluation datasets (e.g., over-focus on single dimensions, multiple-choice formats that don't test generative output), useful as a reference for designing safety evaluation and monitoring processes.

## Evidence and limitations

The blog is based on OpenAI's own API deployment experience and mainly applies to API-style deployments; the authors note different deployment modes involve different cost-benefit tradeoffs and it should not be seen as a universal solution for all actors. Misuse figures are self-reported, and the company's discussion of labor market impacts is preliminary, with OpenAI itself stating it lacks understanding of net effects.

[Source](https://openai.com/index/language-model-safety-and-misuse)
