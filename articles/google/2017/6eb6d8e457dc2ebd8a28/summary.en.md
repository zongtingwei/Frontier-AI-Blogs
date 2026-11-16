---
article_id: 6eb6d8e457dc2ebd8a28
source_content_hash: 448704cf35641926506ae40dfc35b7a51505b06beb98647959d4c2941366fca5
source_summary_hash: 8572fb28ad359fb9fe43687a81b2b018b19e60c09d7120bfaa5177f2f0f29ba3
generated_at: '2026-11-16T12:53:17+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We now correlate spam signals with attachment and sender heuristics
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:18+00:00'
  input_hash: 8c78f17a15dbe180854a1e9775a6ffd2db3fb44b99cbc6f5ea1b525ca7ea5335
---

# Gmail Adds Built-in Protections Against Malicious Attachments

The blog described Gmail’s use of spam signals together with attachment and sender heuristics to predict messages containing new or unseen malware variants, strengthening protection against zero-day threats, ransomware, and polymorphic malware. Gmail also blocked high-risk executable and JavaScript file types. Google said machine learning had helped Gmail achieve more than 99% spam-detection accuracy and that the new protections rejected hundreds of millions of additional messages each day.

## Practical use

Administrators could use the information to understand Gmail attachment filtering and combine it with existing controls that reject virus-containing messages, block sending infected attachments, and prevent infected downloads.

## Evidence and limitations

The more-than-99% accuracy figure and hundreds of millions of messages per day were company-reported metrics, not independent evaluations. The post did not provide false-positive rates or specific test samples.

[Source](https://workspaceupdates.googleblog.com/2017/05/new-built-in-gmail-protections-to.html)
