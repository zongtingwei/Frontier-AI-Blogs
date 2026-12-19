---
article_id: 43862ef771dfba655e31
source_content_hash: ae08aa217ff1177fbf993788db74c818bbde2a639a6bf40407f0f4f55e68a1b0
source_summary_hash: 3ebc12290572d19537cf1f61bceac1fb5875fe983fd83cbdbaa0721c5cec1eba
generated_at: '2026-12-19T06:34:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a single H100 GPU generates proofs at around 110 tokens/second, with
  a proof size
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:25+00:00'
  input_hash: bfde7612dcb0d028c5470d6bce5412947592b4c8d8b309e9760587b491503f21
---

# FlashProve: a zkSNARK prototype system for provable inference in large language models

Anthropic released the open-source FlashProve system, which uses zkSNARKs to let model providers prove that a response genuinely came from a specified model without revealing the weights. On the 4-bit quantized 400B-parameter MoE model Llama 4 Maverick, a single H100 GPU generates proofs at around 110 tokens/second, with a proof size of about 19 MB per 1024-token request and GPU overhead roughly 70–95x that of vLLM native inference, while verification takes only seconds to a dozen-plus seconds on CPU. The system splits offline commitment from online proving, formalizes completeness, soundness, and zero-knowledge properties in Lean, and publishes code, Lean proofs, and documentation under Apache 2.0.

## Practical use

Useful for assessing whether provable inference is feasible for tamper detection, model approval compliance, and text provenance authentication; developers can reproduce or improve the system from the open-source code, Lean formal proofs, and technical report, and the formalized part can help audit cryptographic protocol claims.

## Evidence and limitations

This is a research prototype, not a complete research result: the fast execution code has no formal guarantees; proofs cover integer models and greedy decoding, while floating-point implementations or sampled decoding may diverge; only MoE architectures are supported and the model architecture is not hidden; context is limited to 1024 tokens; and side-channel attacks are not considered. The performance figures are officially self-reported measurements for a specific configuration, and the early prototype was built on the VerInf project before being rewritten with a different proof system.

[Source](https://www.anthropic.com/research/provable-inference)
