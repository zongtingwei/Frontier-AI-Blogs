# Confidential Inference Systems: Design Principles and Security Risks — A Technical Report by Anthropic and Pattern Labs

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/62c937b22479003cd22eae25923a8e28796f9d40760c0a93f49a1628cdff636c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This Version 1.0 technical report, published by Pattern Labs and Anthropic in June 2025, describes confidential computing for AI inference services that protect both user inputs and outputs and model weights and architecture, allowing mutually untrusting parties to run inference through hardware trusted execution environments (TEEs) that isolate and encrypt memory, disable debugging, and generate cryptographically signed remote-attestation documents. Its reference design has three components: a confidential inference service whose enclave program loads and decrypts the model and invokes inference; a model-provisioning process that uses a key management service (KMS) to encrypt weights, with keys decrypted only inside the TEE; and an enclave development and build environment requiring reproducible builds or binary analysis to verify correspondence between binaries and source code. The report distinguishes systemic risks, including TEE hardware, driver, or cryptographic flaws and vendor supply-chain attacks, from introduced risks such as KMS policy misconfiguration, man-in-the-middle attacks, and BYOVE attacks using deprecated vulnerable enclaves; for models with dangerous capabilities requiring SL4/SL5 security, it cites RAND's Securing AI Model Weights recommendation to generate keys inside the TEE and never let them leave its boundary.

## Practical use

The report gives model owners, data owners, and cloud providers a concrete architectural blueprint and threat inventory for confidential inference systems. It can support assessments of the suitability and security gaps of TEE options such as AWS Nitro Enclaves, GCP Confidential Space, and NVIDIA H100 confidential computing.

## Evidence and limitations

The scope is limited to inference confidentiality and excludes leakage during training, finetuning, backups, and other stages; the approach bridging CPU enclaves and accelerators does not encrypt the transmission path and may be vulnerable to side-channel attacks. The threat model assumes attackers control everything outside the TEE, but hardware and cryptographic flaws within the TEE remain systemic risks that this design cannot eliminate.

[Source](https://www-cdn.anthropic.com/8bdb51c584ff7c2eaa286e44311b0a45b57c3ec4.pdf)
