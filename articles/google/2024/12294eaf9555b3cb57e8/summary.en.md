---
article_id: 12294eaf9555b3cb57e8
source_content_hash: 0a3f157b1994bc7c5e125a7935e472ca6c148b33f2444d95aebabcea4beea64d
source_summary_hash: 257eb94d1fe9a38a480ba1428bf27c8e007b849082ac0141229be5c2bc768120
generated_at: '2026-11-16T12:46:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This update gives admins more granular control
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:46:36+00:00'
  input_hash: ef51a2e15b7de292a8efa44cabbb8f531778cf49019d391cce778b3e89ca27aa
---

# Third-Party Apps Can Be Configured by Selected API Scopes

The feature, previously available in open beta, is now generally available. Administrators can restrict third-party apps to selected OAuth 2.0 scopes for Google APIs such as Drive or Gmail, preventing an app from gaining additional access without administrator consent even if it requests new scopes later. This limits data access to what administrators consider necessary.

## Practical use

Administrators can configure app access in the Admin console under Security > API Controls > App Access Controls. The feature is available to all Google Workspace customers and Cloud Identity Free and Premium customers.

## Evidence and limitations

The feature governs requested API scopes; it does not establish an app’s overall security, data-handling practices, or business outcomes. The blog also says gradual rollout visibility could take up to 15 days.

[Source](https://workspaceupdates.googleblog.com/2024/12/configure-third-party-apps-by-select-api-scopes-general-availability.html)
