---
article_id: 3e5d71b347258e084efa
source_content_hash: 48856af6b824988648dd7167885c5b3828ca652ddfca3d0632f3f235a3c8a73a
source_summary_hash: 9c318f4256d8f9e6ced8b0bbad5f5f16a24b4baad20eceee15dabe2eb2b14640
generated_at: '2026-11-16T12:47:06+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re enabling support for multiple Microsoft Exchange endpoints so
  Google Calendar users can view calendar availability
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:47:06+00:00'
  input_hash: 592460378c0568d032f5018c641043b2345255f51362b8c268930ef737592439
---

# Support for Multiple Exchange Endpoints on Google Calendar

Google Calendar Calendar Interop added support for multiple Microsoft Exchange endpoints, allowing users to view availability across multiple Exchange environments. Organizations can add extra Exchange server endpoints for subsidiaries or trusted external partners, and each endpoint must use a unique domain. After an additional endpoint is added, end users should generally see availability within a few hours.

## Practical use

Useful for organizations with multiple Exchange environments, subsidiaries, or external partners that need shared cross-environment availability.

## Evidence and limitations

Administrators must configure endpoints in the Admin console under Calendar Interop management, and each endpoint requires a unique domain. The source does not specify maximum synchronization delays or limits for more complex topologies.

[Source](https://workspaceupdates.googleblog.com/2020/11/support-for-multiple-exchange-endpoints.html)
