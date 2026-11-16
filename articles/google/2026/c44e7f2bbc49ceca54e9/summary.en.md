---
article_id: c44e7f2bbc49ceca54e9
source_content_hash: 966318d86d10101e2b9857f2407aa2a35bc16c4f8df99eaef4ee7952b2b2159f
source_summary_hash: 91b3a6bf716b12231f1e555a1649adcd0a73110ca6152381d30170a80a71a8b6
generated_at: '2026-11-16T12:42:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Google’s introducing a 2029 timeline to secure the quantum era with
  post-quantum cryptography (PQC) migration
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:57+00:00'
  input_hash: a6de73e8c96e981415a87db1728b870baf0c47b853cb55ad30c5acdc29c84bcd
---

# Google Announces a 2029 Timeline for Post-Quantum Cryptography Migration

The blog describes Google's 2029 timeline for post-quantum cryptography (PQC) migration, set in light of progress in quantum computing hardware development, quantum error correction, and quantum factoring resource estimates. Google has adjusted its threat model to prioritize PQC migration for authentication services, reasoning that store-now-decrypt-later attacks make the encryption threat current, while digital signatures require transition before a Cryptographically Relevant Quantum Computer (CRQC). It also notes Android 17 integrating ML-DSA digital signature protection aligned with NIST, building on existing PQC support in Chrome and Cloud.

## Practical use

Offers engineering teams a reference timeline and a threat-model prioritization approach (authentication services first) for planning their own PQC migrations.

## Evidence and limitations

The 2029 timeline is Google's self-set goal; the timing of a CRQC remains an uncertain technical prediction. The cited quantum progress (hardware, error correction, resource estimates) reflects research-level judgments, and actual migration completion depends on Google's future updates.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/cryptography-migration-timeline)
