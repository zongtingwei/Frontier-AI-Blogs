---
article_id: 43862ef771dfba655e31
source_content_hash: 8c00ff2050a11820224c212aba75162950ca07f3024a55d8ac14a10d2b31be9e
source_summary_hash: 4bd587ef10b0f53bb6f2bac11bdcbb934988ce7ac2d676a7ee3ea3c228d40271
generated_at: '2026-11-13T10:55:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We prove an exact integer version of the published weights
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:16+00:00'
  input_hash: 6526fd94e3f2e3ab9bce18c0a3d619fb1523ada3aed423fec8626890d714181c
---

# Progress on provable inference for large language models

The article presents FlashProve, a research prototype that uses zkSNARKs to verify that outputs come from a pre-committed model while hiding the model weights, with code, protocols, and Lean formal proofs released. On 4-bit quantized Llama 4 Maverick, official reports state proof throughput of about 110 tokens per second on a single H100 and roughly 19 MB of proof per 1,024-token request. The scheme proves after the fact, with GPU time overhead about 70 to 95 times the paper's vLLM baseline.

## Practical use

Provides an open-source, researchable approach for model identity verification, inference traffic auditing, and third-party service integrity, and illustrates the boundary between formal protocols and high-performance implementations that must be audited separately.

## Evidence and limitations

It only proves greedy decoding of the integer model, with a current context limit of 1,024 tokens; the fast C++ code has no formal guarantees, the architecture is not hidden, and side channels are not covered. The baseline uses FP8 inference, and the proof does not ensure answer correctness or the absence of other training activity.

[Source](https://www.anthropic.com/research/provable-inference)
