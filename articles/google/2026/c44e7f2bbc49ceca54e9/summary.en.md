---
article_id: c44e7f2bbc49ceca54e9
source_content_hash: 78d3f5d7516e9933a193d7b9f45f42963e3a931e91ce0a0ce1ce12819b10315d
source_summary_hash: df2aa7384ddc7b007b882c68cb5fceda8c34953579669929f0eb28164f48b43b
generated_at: '2026-12-05T00:43:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Google’s introducing a 2029 timeline to secure the quantum era with
  post-quantum cryptography (PQC) migration.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-05T00:44:25+00:00'
  input_hash: c8c60b7496c8578931b0d4adb0232257c1dca4eac6f26817c8bbcefd47e42fc3
---

# Quantum frontiers may be closer than they appear

Google's official blog announced a timeline to complete the migration to post-quantum cryptography (PQC) by 2029, based on progress in quantum computing hardware, error correction, and resource estimates for quantum factoring. The blog notes that encryption faces a real "harvest now, decrypt later" threat, while digital signatures must be migrated before a cryptographically relevant quantum computer (CRQC) appears, so the threat model prioritizes protecting authentication services. It also says Android 17 will integrate ML-DSA-based PQC digital signature protection per NIST standards, and mentions existing PQC support in Chrome and Cloud plus a Cloud blog enterprise readiness guide.

## Practical use

Helps engineering teams understand Google's PQC migration timeline and threat-model prioritization, serving as a reference for planning their own authentication service and digital signature migrations and for the enterprise readiness guide.

## Evidence and limitations

The content reflects Google's official position and timeline and depends on its judgment of quantum computing progress; specific technical details (such as ML-DSA integration) point to other blogs and are not covered here.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/cryptography-migration-timeline)
