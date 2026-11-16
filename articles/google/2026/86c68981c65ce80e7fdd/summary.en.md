---
article_id: 86c68981c65ce80e7fdd
source_content_hash: 4afb32f58032c99d8363fe4afb44a41d682a9b984c2502217eb0cfb631f41643
source_summary_hash: e4ca21d09fe34274cac417bde7037a315e5c7efda8282accba54a16a4604182d
generated_at: '2026-11-16T11:21:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we are increasing the maximum payload size for inline data from 20MB
  to 100MB
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:36+00:00'
  input_hash: c6a48463dd34de8314f9c3d1750c72208b534e05461d317b567af3eb5f3297be
---

# Gemini API Expands File Input Limits and Adds Cloud Storage and External URL Support

The blog introduced public HTTPS URLs, signed URLs, and GCS object registration as new Gemini API input methods at the time, allowing files to be read from existing storage with less backend downloading, forwarding, and repeated uploading. Registered GCS files could be reused across requests, with registration requiring an OAuth identity that had read access to the storage bucket. The maximum inline payload increased from 20MB to 100MB, measured after base64 encoding, with specific limits varying by data type.

## Practical use

It provides a basis for selecting file ingestion methods for multimodal applications: URLs or GCS registration for existing cloud storage, and inline data for smaller immediate inputs, reducing intermediate storage and transfer steps.

## Evidence and limitations

The 100MB limit is not a uniform raw-file-size allowance for every data type. GCS registration requires appropriate authentication and read permissions. The article mentioned the existing Files API's 48-hour file retention but did not claim that this retention rule had been universally removed, and it provided no measured throughput or latency results.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-new-file-limits)
