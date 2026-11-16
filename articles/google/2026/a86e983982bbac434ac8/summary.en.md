---
article_id: a86e983982bbac434ac8
source_content_hash: 93213352cbb3e6006b261419ace49853bdc34b7bb2102af07b58090927c06296
source_summary_hash: 96a98a27e494590d5becebef4743cbb364174389e9ec0aaff66e87c679dad7c8
generated_at: '2026-11-16T13:17:45+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Indirect prompt injection (IPI) is an evolving threat vector targeting
  users of complex AI applications
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:17:45+00:00'
  input_hash: bc07da828b7ae01104621a330814bf2adc82c4d9e728689b23aee8ce4bd7e70b
---

# Google Workspace’s Continuous Approach to Mitigating Indirect Prompt Injection Attacks

The blog describes how Google Workspace with Gemini continuously addresses indirect prompt injection (IPI) through human and automated red teaming, the Google AI Vulnerability Rewards Program, publicly disclosed attack intelligence, and a vulnerability catalog. Google uses Simula to expand newly discovered attacks into synthetic variants; the blog reports a 75% increase in synthetic data generation speed. The resulting data supports deterministic policy updates, machine-learning defense retraining, LLM prompt engineering, Gemini model hardening, and comparative evaluations with defenses enabled and disabled across Workspace apps such as Gmail and Docs.

## Practical use

The approach provides a concrete reference for designing defense-in-depth for AI applications: discover and reproduce attacks, catalog them, expand coverage with synthetic data, update policies or models, and measure changes through end-to-end before-and-after testing.

## Evidence and limitations

The post primarily reports Google’s internal security processes and evaluation framework. The 75% figure concerns synthetic data generation speed and does not represent a reduction in attack success rate. The reported evidence comes from simulated attacks and standardized assets, so it does not directly establish security for every real-world environment, application, or future attack.

[Source](https://blog.google/security/google-workspaces-continuous-approach-to-mitigating-indirect-prompt-injections)
