---
article_id: 30f48121decc708b123e
source_content_hash: 3d426e600d4f35d2f194570a4111025abd299ce430cb71c43b5cdb1a41390c69
source_summary_hash: 37da76767d57a38ccb68aed960ddcbab1dbefa44bd4f4d2f569e673a1f5498bf
generated_at: '2026-12-19T06:34:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'limited preview of the GPT‑5.6 series: Sol, our flagship model'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:06+00:00'
  input_hash: 44d8cc9375ec7eb682a72454a87f6d6eb5f3899de1e50d7b33d6fb46cb82ee59
---

# Previewing GPT-5.6 Sol: a next-generation model

OpenAI's blog previews the GPT-5.6 series: flagship model Sol, balanced model Terra (2x cheaper than GPT-5.5), and low-cost model Luna, with API and Codex access limited to a small set of trusted partners during preview. Sol introduces a max reasoning tier and a subagent-based ultra mode, with gains on benchmarks including Terminal-Bench 2.1, GeneBench v1, ExploitBench, and ExploitGym, but it does not reach the Cyber Critical threshold of the Preparedness Framework. The post also describes a layered safety stack (training-time constraints, real-time classifiers, account-level review), over 700,000 A100-equivalent GPU hours of automated red-teaming, pricing (Sol at $5/$30 per million tokens, among others), and a deployment plan with up to 750 tokens/second on Cerebras.

## Practical use

Readers can learn the positioning, pricing, and cache billing rules of the three GPT-5.6 tiers, plus the access scope and limits of the preview phase. Developers interested in safety evaluation and defenses can see how each layer (layered blocking, automated and expert red-teaming) operates and what preview-period blocks and latency to expect.

## Evidence and limitations

Benchmark results are OpenAI's self-reported figures, and some latency and cost estimates come from offline simulation, so real-world performance may differ substantially. OpenAI states benchmarks cannot cover all use cases, preview defenses may falsely block legitimate dual-use security work, general availability timing is undetermined, and reported safety performance still needs validation during the preview.

[Source](https://openai.com/index/previewing-gpt-5-6-sol)
