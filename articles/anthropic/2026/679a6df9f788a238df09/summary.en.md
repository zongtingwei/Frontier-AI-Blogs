---
article_id: 679a6df9f788a238df09
source_content_hash: f5e47f9cd7a7e7157fe7c3583340c03ab84079d839cc3e5c13c20e7842491436
source_summary_hash: e2af57cb86d16886782c7b9b2b1a407f6dd700bbaa404f92a1f424be482c911c
generated_at: '2026-12-22T05:58:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: if you have ZDR and aren't eligible to use it with Opus 5.6
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:48+00:00'
  input_hash: cedaa581617e4a67d1907e18398c4e912994ff1f933a3261df7c0131f3b20064
---

# Claude Opus 5.6 requires data retention by default

This changelog announces that Claude Opus 5.6 requires data retention by default, whether used directly through Anthropic or via a cloud provider. If a user has enabled Zero Data Retention (ZDR) on the Claude API but is not eligible to use it with Opus 5.6, requests will return errors until data retention is enabled.

## Practical use

Helps API users with ZDR understand they need to adjust their data retention settings before calling Claude Opus 5.6, avoiding failed requests.

## Evidence and limitations

It is only a brief changelog entry, with no details on retention periods, eligibility conditions, or effects on other models.

[Source](https://claude.com/changelog/claude-opus-5-6-data-retention)
