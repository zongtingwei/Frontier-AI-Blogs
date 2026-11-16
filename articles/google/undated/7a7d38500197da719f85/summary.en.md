---
article_id: 7a7d38500197da719f85
source_content_hash: 780036f62549afbd39468f66b1480fc83d0b15a3ff167058df2e5bc3fbb5895c
source_summary_hash: 9f802efa64906d03bf3b5b164740266b7caa59ba74639f9d45b4a06297825471
generated_at: '2026-11-16T15:51:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: evaluating a proprietary Google DeepMind model (Gemini 2.5 Flash Lite)
  against a selection of the private AILuminate benchmark corpus
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:47+00:00'
  input_hash: 9774a98f315c9849aebd4fe3fb9c6129a6a4d9f9860dbb764903a268d987e61b
---

# Double Blind Evals: Resolving the Dual Confidentiality Dilemma in AI Safety Auditing

This technical report proposes a Double-Blind Evaluation (DBE) framework that uses hardware-encrypted secure enclaves to solve the dual confidentiality problem in AI safety evaluations: evaluators keep benchmark prompts private to prevent data leakage, while model owners keep proprietary weights and inference code private. The implementation uses NVIDIA H100 confidential GPUs on GCP Confidential Space (Intel TDX host memory encryption) with OpenMined PySyft, with hardware remote attestation (IETF RATS), reproducible builds, layer-by-layer TCB measurement, and a syft-restrict allowlist for untrusted code; both parties upload encrypted models and benchmarks that run in the enclave and return only aggregate results, with short enclave lifetimes and under 5% compute overhead. In a claimed first-of-its-kind pilot with AVERI and MLCommons, the team evaluated the proprietary Google DeepMind Gemini 2.5 Flash Lite on previously unused held-out AILuminate prompts (AIRR 1.4, covering CBRNE, cyberattack, hate speech, self-harm, violent crime, etc.), and worked with Singapore AISI on a private prompt set of harmful-content elicitation in the Singapore context. The report says this is the first cryptographic simultaneous protection of one party's frontier proprietary weights and another's closed benchmark, following a 2024 OpenMined pilot with UK AISI and Anthropic (GPT-2 on a 5-line CAMEL-bio sample) that was only a proof of concept.

## Practical use

Provides independent evaluation bodies and national AI safety institutes — organizations that must assess proprietary frontier models while protecting non-public benchmarks — with a reference technical design and process. The report details the enclave attestation mechanisms, TCB composition, a 7-step PySyft workflow, and known engineering and security shortcomings, useful for designing confidential evaluation protocols or assessing the trust boundaries of such schemes.

## Evidence and limitations

Conclusions rest on a single pilot: Gemini 2.5 Flash Lite inference could not be fully implemented with open-source library methods, some code was unreviewable or excluded from the allowlist, and AVERI accepted the overall setup after being informed. The Confidential Space guest OS build was not independently reproducible due to a private signing key; attestation signing and verification relied on Google services; and confidentiality guarantees assume the cloud and hardware vendors do not collude. No evaluation scores are reported, outputs were interpreted by AVERI staff, and the report reflects single-case deployment experience rather than systematic safety evidence.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/piloting-the-worlds-first-double-blind-ai-evaluations/double-blind-evaluations-technical-report.pdf)
