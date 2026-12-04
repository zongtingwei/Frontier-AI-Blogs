---
article_id: 18ad8f176209dd9c9a3e
source_content_hash: 6a0fc15aa451a654ad26c4b576a5a93a4b1d34e996ad02ae127b389c452532ae
source_summary_hash: 7f94538e52b277a78861cebaff5471c45ac638f38ce3ce3c618e3fc888156eaf
generated_at: '2026-12-04T12:15:45+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Two more things change with these releases, whichever API version you
  send
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:46+00:00'
  input_hash: 20d942f68ca913d59d28323a62e48e8a20d8d1fbc56b61dd3d77c09ecbfd3dfd
---

# API 2026-10-21 and New SDK Defaults and Licensing

The blog states that API `2026-10-21` had been released with a migration guide. New major versions sending it by default were Python SDK 2.0.0, TypeScript SDK 1.0.0, C# SDK 13.0.0, Go SDK 2.0.0, Java SDK 3.0.0, PHP SDK 1.0.0, Ruby SDK 2.0.0, and `ant` CLI 2.0.0. Regardless of the API version sent, these releases contain their own breaking changes, and their license changes from MIT to Apache 2.0.

## Practical use

It lets teams check upgrade scope by language while planning API migration, breaking-change testing, and license review.

## Evidence and limitations

Specific API or SDK breaking changes are not listed; actual compatibility requires the migration guide and release documentation.

[Source](https://claude.com/changelog/api-version-2026-10-21)
