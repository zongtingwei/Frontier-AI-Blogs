---
article_id: ab5a61fc2dbec5e2dca3
source_content_hash: 357c62f69d0d2fe21c83084abebca949743affee34a6d810d66dac5f1699e2f4
source_summary_hash: 3901741164337e34dd0299ca8021b7dedf08057f6a4bc11835b222d600ef466d
generated_at: '2026-11-13T15:30:07+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: a system that securely uses confidential computing technologies to
  implement an AI model
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 9eae9ccb09050f9febf236039f349ded7dd7361eeab56d18552353318655158b
---

# Confidential Inference Systems: Design Principles and Security Risks — A Technical Report by Anthropic and Pattern Labs

This Version 1.0 technical report, published by Pattern Labs and Anthropic in June 2025, describes confidential computing for AI inference services that protect both user inputs and outputs and model weights and architecture, allowing mutually untrusting parties to run inference through hardware trusted execution environments (TEEs) that isolate and encrypt memory, disable debugging, and generate cryptographically signed remote-attestation documents. Its reference design has three components: a confidential inference service whose enclave program loads and decrypts the model and invokes inference; a model-provisioning process that uses a key management service (KMS) to encrypt weights, with keys decrypted only inside the TEE; and an enclave development and build environment requiring reproducible builds or binary analysis to verify correspondence between binaries and source code. The report distinguishes systemic risks, including TEE hardware, driver, or cryptographic flaws and vendor supply-chain attacks, from introduced risks such as KMS policy misconfiguration, man-in-the-middle attacks, and BYOVE attacks using deprecated vulnerable enclaves; for models with dangerous capabilities requiring SL4/SL5 security, it cites RAND's Securing AI Model Weights recommendation to generate keys inside the TEE and never let them leave its boundary.

## Practical use

The report gives model owners, data owners, and cloud providers a concrete architectural blueprint and threat inventory for confidential inference systems. It can support assessments of the suitability and security gaps of TEE options such as AWS Nitro Enclaves, GCP Confidential Space, and NVIDIA H100 confidential computing.

## Evidence and limitations

The scope is limited to inference confidentiality and excludes leakage during training, finetuning, backups, and other stages; the approach bridging CPU enclaves and accelerators does not encrypt the transmission path and may be vulnerable to side-channel attacks. The threat model assumes attackers control everything outside the TEE, but hardware and cryptographic flaws within the TEE remain systemic risks that this design cannot eliminate.

[Source](https://www-cdn.anthropic.com/8bdb51c584ff7c2eaa286e44311b0a45b57c3ec4.pdf)
