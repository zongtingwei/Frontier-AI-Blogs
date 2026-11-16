---
article_id: 2149ea33ed8059b8ae81
source_content_hash: 953fb9d487767bbb2dca0e4c62655f964e72e9f0efa67b2be188887374f67ae9
source_summary_hash: 480956e98846dd89d787a64e2299af2777edec7dade49358d67962999da07886
generated_at: '2026-11-16T15:52:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini 3 Pro significantly outperforms Gemini 2.5 Pro across a range
  of benchmarks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 73d434c0280eee8d2ba687a1b364633150d9b456a25c126b96db04fab02f76d2
---

# Gemini 3 Pro Model Card

This is the System/Model Card for Gemini 3 Pro, released in November 2025. It is a sparse mixture-of-experts transformer with native text, image, audio, and video input, a 1M-token context window, 64K-token output, and an optional Deep Think reasoning mode; it was trained on Google TPUs with JAX and ML Pathways on public web, code, licensed, user, and synthetic data processed via deduplication, robots.txt compliance, and safety filtering. Google reports it significantly outperforms Gemini 2.5 Pro on reasoning, multimodal, and agentic tool-use benchmarks (though no score tables are included); automated safety evaluations show a 7.9% improvement in tone, a 3.7% reduction in unnecessary refusals, and a 10.4% decline in a text safety metric that human review mostly deemed false positives or non-serious; under the September 2025 Frontier Safety Framework it did not reach Critical Capability Levels across CBRN, cyber, malicious manipulation, ML R&D, and alignment, though cybersecurity v1 hard tasks solved 11/12 hit an alert threshold while v2 end-to-end was 0/13. Known limitations include hallucinations, occasional timeouts, a January 2025 knowledge cutoff, improved-but-remaining jailbreak vulnerabilities, and possible performance degradation in multi-turn conversations.

## Practical use

Developers and safety researchers can use the card to understand the model architecture, training data and filtering pipeline, distribution channels (Gemini App, Vertex AI, AI Studio, Gemini API), and safety/frontier-risk evaluation methods when selecting models, ensuring compliance, and managing risk; the report also states all Gemini 3 family derivatives are based on this model.

## Evidence and limitations

The report is Google's self-description; benchmark and safety results come from internal automated evaluations without detailed score tables, and Google notes new evaluation methods are not directly comparable to older model cards. Automated safety metrics have false positives/negatives requiring human review, Deep Think results match the base model, jailbreaks and multi-turn degradation remain open risks, and the report is updated over time.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf)
