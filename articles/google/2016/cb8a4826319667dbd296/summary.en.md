---
article_id: cb8a4826319667dbd296
source_content_hash: 1ed62f3b38e1e7115838fc370a2e319bba8c8594a72700a3c5af302db9ef675d
source_summary_hash: 2898c42b979a8e405f1997ba36ac77bae784463ae95fe86be0d2b4e37835792f
generated_at: '2026-11-16T12:54:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: If a user outside of your domain views or takes action on a document
  explicitly shared with them
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:02+00:00'
  input_hash: 0cc44c297bf5c083a5fd115742c27b47f5c79f21a311bc8b3f6b0f609119e902
---

# Google Drive Auditing and Reports API Improvements

Google improved Drive audit logs in the Admin console and the Reports API. When an external user viewed or acted on a file explicitly shared with an individual or specific group, the log began showing that user and event; external activity on a file shared publicly by link was recorded as an anonymous edit event. The Reports API also added aggregated behavior statistics for actions such as creating, editing, viewing, and trashing files. The first two features were limited to Google Apps Unlimited and Google Apps for Education customers.

## Practical use

Administrators could use more specific shared-file events to track external access and use the API to aggregate organizational Drive activity.

## Evidence and limitations

External-user identification and the public-link event enhancement were limited to the two editions named in the article. The new aggregate metrics were available only through the Reports API, and the blog did not state retention periods or accuracy.

[Source](https://workspaceupdates.googleblog.com/2016/09/better-google-drive-auditing-and.html)
