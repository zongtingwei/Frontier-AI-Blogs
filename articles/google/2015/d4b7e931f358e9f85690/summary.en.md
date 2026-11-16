---
article_id: d4b7e931f358e9f85690
source_content_hash: 1f08221372e06523e5d1105341c5771d3fef1d35ba7fad363c768865fab92559
source_summary_hash: e0eade560e833179b25cd175c8f6e5424b92308aa870a015124b45c0127420c3
generated_at: '2026-11-16T12:54:21+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Gmail DLP will automatically check all outgoing emails from the Sales
  department
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:21+00:00'
  input_hash: e1b7128d4bcd3c5ae3500c285fd50854decaff9eae57f24a63d100f5b6a7ffbe
---

# Data Loss Prevention for Gmail

The blog introduces Gmail Data Loss Prevention for Google Apps Unlimited customers, using predefined detectors or custom keywords and regular expressions to inspect outgoing email and common attachments. Administrators could quarantine messages for review, ask users to modify the content, or block sending and notify the sender; examples include credit card numbers and confidential project codenames.

## Practical use

Useful for administrators who need rule-based checks on outgoing mail to reduce accidental disclosure of customer card data or internal project information.

## Evidence and limitations

At the time, the feature was limited to Google Apps for Work Unlimited customers and required administrator configuration. The post describes rule actions but provides no false-positive, false-negative, or measured leak-reduction data.

[Source](https://workspaceupdates.googleblog.com/2015/12/keeping-data-secure-with-data-loss.html)
