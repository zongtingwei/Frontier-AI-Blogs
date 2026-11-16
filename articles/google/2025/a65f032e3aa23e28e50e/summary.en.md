---
article_id: a65f032e3aa23e28e50e
source_content_hash: 2fd27575047a6a4b89b7eebfbfad48ce1141e904e0cee24bafbe1cc191ab98a8
source_summary_hash: d1ecf1028b48550f71654fe211d3d215240d9a3e87a68fbb4d1056f829d74b24
generated_at: '2026-11-16T11:36:46+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Admins can create custom labels or leverage existing Drive labels within
  Gmail
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:46+00:00'
  input_hash: d4641d3e29127cbd278098cc953a0439bc5780dba4d98ce34a648dbe3fbdfe30
---

# Gmail data classification labels reach general availability

The blog announced a gradual general availability rollout of Gmail data classification labels starting April 23, 2025. Administrators could create custom labels or reuse Drive labels to classify email by department, type, and sensitivity, combining them with DLP rules to apply labels automatically or restrict sending. Earlier enhancements included immediate rule enforcement on the web, sensitive content snippets, label audit logs, and Android and iOS support; immediate enforcement on mobile was then expected in May.

## Practical use

Administrators could define policies such as blocking externally addressed internal email or automatically labeling sensitive financial messages, and analyze enforcement through label audit records. Classification labels could be enabled by domain, group, or user.

## Evidence and limitations

Label management and manual classification had different edition eligibility from label-based DLP rules, so subscription eligibility required separate checks. Mobile support did not mean immediate rule enforcement was already available on mobile. The source provided no measured reduction in data breaches.

[Source](https://workspaceupdates.googleblog.com/2025/04/data-classification-labels-for-gmail-generally-available.html)
