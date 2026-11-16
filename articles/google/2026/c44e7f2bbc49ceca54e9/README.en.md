# Google Announces a 2029 Timeline for Post-Quantum Cryptography Migration

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-25

The blog describes Google's 2029 timeline for post-quantum cryptography (PQC) migration, set in light of progress in quantum computing hardware development, quantum error correction, and quantum factoring resource estimates. Google has adjusted its threat model to prioritize PQC migration for authentication services, reasoning that store-now-decrypt-later attacks make the encryption threat current, while digital signatures require transition before a Cryptographically Relevant Quantum Computer (CRQC). It also notes Android 17 integrating ML-DSA digital signature protection aligned with NIST, building on existing PQC support in Chrome and Cloud.

## Practical use

Offers engineering teams a reference timeline and a threat-model prioritization approach (authentication services first) for planning their own PQC migrations.

## Evidence and limitations

The 2029 timeline is Google's self-set goal; the timing of a CRQC remains an uncertain technical prediction. The cited quantum progress (hardware, error correction, resource estimates) reflects research-level judgments, and actual migration completion depends on Google's future updates.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/cryptography-migration-timeline)
