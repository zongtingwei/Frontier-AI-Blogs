---
article_id: c38a32175954cd1ffa74
source_content_hash: 8c57743fe0df6e8e6678bd4b0e0bdeebb3957e92f8faf934c0620661749feea1
source_summary_hash: bae2d788535dfaef4448fa233a885f139c11f35a125a38a64559a8abe9ca09cd
generated_at: '2026-11-16T11:43:09+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When turned on, snippets will log the matched content that triggered
  a DLP violation
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:09+00:00'
  input_hash: e5a1644459bc2569a4ae9ddbcecf44f6dcca9b079221ee89aaadb009d3333c35
---

# Sensitive Content Snippets for DLP Violations

Admins can enable Sensitive Content Snippets for DLP events in Drive, Chat, and Chrome. The security investigation tool records limited context about the matched content that triggered a violation, including the detector ID, starting character, and matched length, helping administrators assess actual risks, identify false positives, and choose a response. The feature is off by default.

## Practical use

Security investigators can review limited trigger context alongside a DLP alert to distinguish genuine leakage risks from false positives and decide on follow-up action.

## Evidence and limitations

Admins reviewing snippets need the “view sensitive content” privilege, and only super administrators can hide or unhide sensitive data. The feature is disabled by default and limited to the listed Workspace, Cloud Identity Premium, and BeyondCorp Enterprise customers.

[Source](https://workspaceupdates.googleblog.com/2023/12/data-loss-prevention-rule-violation-snippets.html)
