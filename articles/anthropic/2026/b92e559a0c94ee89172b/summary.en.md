---
article_id: b92e559a0c94ee89172b
source_content_hash: 10731eaf292f3a936a8a13b941aa93a6cc279660bd1f58d7f3a1573e012cbd59
source_summary_hash: 6b7455248a7d88b80b1fe74d5ee414b210f0c4b52d3c097a37905dd07981985d
generated_at: '2026-12-10T07:39:52+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The IP Allowlist API is in beta for eligible Claude Enterprise and
  Claude Console organizations
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-10T07:39:52+00:00'
  input_hash: 66f57a04caf1eda3776555b9ad8c78b31be5e0a01de876878296f9f62d6c7d15
---

# IP Allowlist API launches in beta

The blog announced that organizations could read and replace their IP allowlists through the Admin API. To read the current list, they could call GET /v1/organizations/ip_allowlist with the admin-ip-allowlist-2026-10-22 beta header. The API was available to eligible Claude Enterprise and Claude Console organizations.

## Practical use

It provides the endpoint, request header, and documentation reference needed to automate IP allowlist reads and replacements.

## Evidence and limitations

The feature was in beta, restricted to eligible organizations, and subject to change during testing. The update does not describe other operations or provide a stability commitment.

[Source](https://claude.com/changelog/ip-allowlist-api-beta)
