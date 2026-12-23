---
article_id: 68813f6a65a1f9ab4926
source_content_hash: ad3065550c7460dac027fee88ce5905c324cdbc27701e7cdcc17c0e7a525381e
source_summary_hash: a4e63c820bf59deb4c1e3dc489dedce81420dd4f27e6602b4542205886718f49
generated_at: '2026-12-23T01:40:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: can view and test telemetry destinations but can’t change them
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:50+00:00'
  input_hash: 79d64ae89a090547831b8cc93cde1d41fac68488245554447940b07fe1369cfd
---

# Console API keys can now only view and test telemetry destinations

The changelog announces a permission change for Console API keys (including Admin API keys): they can now only view and test telemetry destinations, no longer add, modify, or delete them. To make those changes, users must use the OpenTelemetry settings in the Console, run 'ant auth login --admin --profile otel-setup' as an admin, or use an org:admin token from a service account.

## Practical use

Helps admins understand the permission boundaries of API keys and choose the correct method when configuring or modifying telemetry destinations.

## Evidence and limitations

This is only the official changelog's permission description at the time; exact command usage should be verified against the latest official documentation.

[Source](https://claude.com/changelog/api-keys-view-telemetry-destinations)
