---
article_id: 6de85354a8f4eacb2686
source_content_hash: a7dee735ec28729ef2d434ce2ce8e50872a1faab994839a08071642440485cee
source_summary_hash: e38fbafd2a04149277cb47adb864126eee202ba8b9eb611919ad9c228f45c534
generated_at: '2026-11-16T11:30:49+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The SDK allows Android applications to run offline by storing and processing
  data locally
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:30:50+00:00'
  input_hash: b50c697eb086b6ebc30645bce29147b143b0a5631b4e0746687cf02595d3f729
---

# Google and WHO collaborate on an offline-capable Android FHIR SDK

The blog describes Google's collaboration with WHO on an open-source Android SDK using FHIR standards to address fragmented data formats and difficulties exchanging healthcare data. The SDK supports local storage and processing, offline operation, synchronization when connected, and data access and search components; Google stated that application data is strongly encrypted and that the SDK does not send or share data with Google. WHO was using it to develop EmCare, a decision-support application for emergency settings based on SMART Guidelines, while broader SDK release remained planned.

## Practical use

The work offers an architectural reference for healthcare applications in areas with unreliable connectivity, including offline-first operation, standardized data exchange, and guideline-based decision-support components.

## Evidence and limitations

The article describes an SDK under development and intended application directions, without measured deployment scale, development time savings, or clinical outcomes. Encryption and the absence of data sharing with Google are design and functionality statements in the article, not independent security audit findings.

[Source](https://blog.google/innovation-and-ai/technology/health/working-who-power-digital-health-apps)
