---
article_id: fa4cc4be248f1484951a
source_content_hash: 0ad086e951136a0bf25ed2a0a987f9af51b12bca2958fd7e7516db6e38148342
source_summary_hash: 74cd0f8a39764621ceb6bd67fb6e07750144077567091f566501aede3e11a6ef
generated_at: '2026-11-16T11:33:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: which removed any existing members from the local administrators group
  before adding the newly requested ones.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:41+00:00'
  input_hash: 875c79bc9536a6a76d767ee0b5fd74ac9c7990f0e99d313e6f8514031add1255
---

# Updated Windows Local Administrator Access Controls in Google Endpoint Management

The blog describes updated administrative privilege settings for Windows 10 and Windows 11 devices managed by Google Endpoint Management, simplifying configuration and providing more flexibility when managing specific Workspace users while preserving local administrator access. The previous “Replace” behavior removed all existing members of the local administrators group before adding the newly requested members; the post stated that the update was available at the time but did not explain the precise behavior of the new options.

## Practical use

It can inform a review of whether device permission policies need to preserve existing local administrators and guide subsequent configuration changes using the management documentation.

## Evidence and limitations

The body does not detail the specific modes replacing “Replace” or migration behavior. Listed editions were Business Plus, Enterprise Standard/Plus, Enterprise Essentials/Essentials Plus, Frontline Starter/Standard/Plus, Cloud Identity Premium, Education Standard/Plus, and the Endpoint Education add-on; there was no end-user setting.

[Source](https://workspaceupdates.googleblog.com/2026/02/improvements-to-local-controls-Windows-devices.html)
