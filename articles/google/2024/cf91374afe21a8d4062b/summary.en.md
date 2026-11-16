---
article_id: cf91374afe21a8d4062b
source_content_hash: 60830110d790abc975a967c4b158ba4f8d7f4d424d5595e5f557b68ae521fe42
source_summary_hash: f515fbf2843240c001c06fc41128678350acc8b18a7d9831a82af6e8ca904ab5
generated_at: '2026-11-16T11:40:24+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Specifically, you can now configure apps to be limited by selected
  OAuth 2.0 Scopes for Google APIs
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:40:24+00:00'
  input_hash: 75440790bb1a8a3afdac74ac71ce2e8a44c139850c4d6c0e75098e083a0972c0
---

# Open Beta: Configure Third-Party Apps by Selected API Scopes

Google Workspace administrators gained a more granular third-party app access control that limits an app to selected OAuth 2.0 scopes for Google APIs, such as Drive or Gmail. Compared with marking an app Trusted or Limited, this control helps prevent an app from expanding data access later when it requests additional API scopes without administrator approval.

## Practical use

Admins can restrict third-party applications to the specific API scopes required for their work, reducing unnecessary data exposure, through Security > API Controls > App Access Controls in the Admin console.

## Evidence and limitations

This was an open beta at the time and was available to Google Workspace and Cloud Identity Free or Premium customers. The post describes a permission-control capability and reports no measured security improvement or reduction in risk.

[Source](https://workspaceupdates.googleblog.com/2024/08/configure-third-party-apps-by-select-api-scopes-open-beta.html)
