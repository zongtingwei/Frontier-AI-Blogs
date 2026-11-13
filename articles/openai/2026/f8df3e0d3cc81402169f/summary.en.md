---
article_id: f8df3e0d3cc81402169f
source_content_hash: e9c90a75f69bda3ab0bc32f3bc087ec0d2bd4c44465c5e3d42bec1604d21ec72
source_summary_hash: e0d8e0559de1ddb143039ac8f98b22400ded744bcf9a908c3177d82037d0bfb4
generated_at: '2026-11-13T10:47:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑Red is trained using self-play reinforcement learning, where the
  model and a collection of diverse defender LLMs
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:02+00:00'
  input_hash: 851435d2278420aa1b0f37c750ff9f31b3cd834c75fb490b5a374107d9d638ea
---

# GPT-Red: Unlocking Self-Improvement for Robustness

The article introduces GPT-Red, an internal automated red-teaming model that uses self-play reinforcement learning against a diverse set of defender models to generate prompt injection attacks, with attack samples fed into adversarial training for GPT-5.6. Officially reported results: it successfully attacked 84% of scenarios in a reproduced indirect prompt injection environment versus 13% for human red teams, and GPT-5.6 Sol's failure rate under its direct injection attacks dropped to 0.05%. The article also shows vending agent and Codex data exfiltration tests, emphasizing combining human red teams, layered defenses, and monitoring.

## Practical use

Provides a reference for building automated attack generation, adversarial training, and held-out scenario evaluation pipelines, and cautions that both task capability and over-refusal should be checked, so reduced normal operation is not mistaken for improved safety.

## Evidence and limitations

Data come from official evaluations; the human comparison, 0.05% failure rate, and real agent cases each have specific environments and statistical definitions, so they cannot be generalized as universal safety guarantees across deployments. GPT-Red was internal-only at the time.

[Source](https://openai.com/index/unlocking-self-improvement-gpt-red)
