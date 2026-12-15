---
article_id: 6f71303a88d8ce7acf60
source_content_hash: 8a3f035c817e6875543b12b962b71fb62f2187cdd5d922bc0ce9c040dcfb64ff
source_summary_hash: 5a67d8cbc88123f4040ef03e05ec29bc9df0e87478681c453c452b4a4512322a
generated_at: '2026-12-15T03:52:29+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: You can list the plugins in your organization, publish new plugins
  and versions
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:52:29+00:00'
  input_hash: 36b985c000e76dce8a27dff40fe0789559d625b947803fa39c2565223d99a586
---

# Plugins API becomes generally available for enterprise plugin management

The blog announced general availability of the Plugins API for eligible Claude Enterprise organizations, allowing their own tools to list plugins, publish plugins and versions, select member versions and access, download version files for review, and inspect a Git marketplace before connecting it. A release pipeline could upload a new version and switch members back to their previous version if something broke.

## Practical use

It allowed organizations to incorporate plugin publishing, version pinning, access control, review, and rollback into existing management tools and release workflows.

## Evidence and limitations

Availability was restricted to eligible Claude Enterprise organizations. A primary owner had to create an Enterprise Admin API key under Organization settings > API, with read:plugins for viewing and write:plugins for publishing, setting versions, or changing access.

[Source](https://claude.com/changelog/plugins-api-is-generally-available)
