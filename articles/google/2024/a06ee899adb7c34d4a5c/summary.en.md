---
article_id: a06ee899adb7c34d4a5c
source_content_hash: 00c46189b7be77cf4c3947185efd8f4c24e6b86df5d17ac06c85fcceb0d2e1ee
source_summary_hash: 156b8394a5245cc63900b5996746ffcf8be7e6ae553a85d92d024891cc08f67c
generated_at: '2026-11-16T11:40:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Today, we’re expanding these protections by enabling admins to combine
  DLP rules with Context-Aware Access conditions
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:40:25+00:00'
  input_hash: 9b4ae46b04487755e435aa11fb6cde9793348dfc1e15d7c372220e0537a59d17
---

# Combine DLP Rules with Context-Aware Access to Restrict File Downloading, Printing, and Copying

Google Workspace administrators can combine Data Loss Prevention (DLP) rules with Context-Aware Access conditions to decide, based on context such as a user’s location or IP address, whether to enforce Information Rights Management on specific files. The controls can restrict downloading, copying, and printing, extending context-based access control from an entire application to the document level.

## Practical use

Organizations can apply finer-grained exfiltration protection to sensitive Drive files according to device or network context, such as allowing file actions only when access conditions are met.

## Evidence and limitations

The feature was off by default and required a DLP rule with an attached CAA access level; user actions depended on administrator configuration. The post reports a control mechanism rather than measured prevention results and limited availability to the listed Enterprise, Education, Frontline, and Essentials editions.

[Source](https://workspaceupdates.googleblog.com/2024/07/combine-data-loss-prevention-rules-with-context-aware-access-conditions-for-more-file-protections.html)
