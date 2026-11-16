---
article_id: 9ba2aa989d897af52646
source_content_hash: 3643353ad7f86689656f8deed1b7b27f9e3738e248de77cd0ccb58e13c5eda2e
source_summary_hash: a3d76b0f7be15521b0b03d15e0d152c2a4b1968bf3d22b6758b34dcd0dbdd85d
generated_at: '2026-11-16T12:56:38+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we recently extended the time limit for application usage activity
  reporting data provided by the Admin SDK Reports API
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:56:39+00:00'
  input_hash: a1a2941f63ca74f8f460f383d256d76aa482d4e936cfe73e0600dc147ca94719
---

# Admin SDK Reports API Limit Extended to 15 Months

The historical range for application usage activity reports from the Admin SDK Reports API was extended from six months to 15 months, or 450 days. The change began on September 2, 2014; the full 15-month history was expected to be available on May 30, 2015, with records back to March 6, 2014. The Admin console Reports UI and the Audit reports API remained limited to six months.

## Practical use

Useful for longer-term application usage analysis, historical audit preparation, and administrative reporting.

## Evidence and limitations

The extension applied only to the application usage activity Reports API, not the Reports UI, Audit reports API, or Audit UI. The dates and availability described are historical plans from the blog.

[Source](https://workspaceupdates.googleblog.com/2014/10/admin-sdk-reports-api-limit-extended-to.html)
