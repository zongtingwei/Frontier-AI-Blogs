---
article_id: 6d667daca636b06f6f23
source_content_hash: 584303c0c0b5302500722748dbddef02960bd84b60a051d11db0d511bc384363
source_summary_hash: cbc54acde08ed842b39bf2e87206e7e1743b83c9d7a1e9dacdd4969315cd3e5f
generated_at: '2026-11-16T11:38:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Beginning today, data classification labels will be available when
  using the Gmail app on mobile Android and iOS
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:18+00:00'
  input_hash: 0710f008ac69c7e4ba390d5f769e876587767025ca1e55b15305f2feeafa46cb
---

# Gmail data classification labels expand to Android and iOS

The blog introduced Android and iOS support for Gmail data classification labels, which remained in open beta, covering mobile message composition, reading, and conversation threads. Once administrators enabled labels, users could select them through the “Classification” menu when composing, replying to, or forwarding messages; labels could be enabled by domain, group, or individual user. Android support was available at the time, while the iOS rollout began on February 11, 2025, with visibility taking up to 15 days.

## Practical use

It could extend organizational email classification workflows to mobile work and help distinguish licensing requirements for manual labeling from those for label-based DLP rules.

## Evidence and limitations

The feature was still in open beta, rather than generally available, and depended on administrator configuration. Eligible editions differed between label management/manual classification and DLP rules using labels as conditions or actions; Cloud Identity Premium required a Gmail-eligible Workspace edition for the latter. The source provided no evaluation of data-leak prevention effectiveness.

[Source](https://workspaceupdates.googleblog.com/2025/02/gmail-data-classification-labels-android-ios.html)
