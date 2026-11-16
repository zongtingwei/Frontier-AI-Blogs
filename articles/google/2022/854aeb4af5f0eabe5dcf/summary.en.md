---
article_id: 854aeb4af5f0eabe5dcf
source_content_hash: cc5d72c9116e92e1e4af3b5800f7a2b791def9fbeb154568be5f19252ddae272
source_summary_hash: bfcf8012a9cece7fac1025a45b1b3d9f8952ece731755244e1d189859e8dabc7
generated_at: '2026-11-16T11:52:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: delegate their credentials to collaborators to allow them to refresh
  or edit analysis as needed
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:43+00:00'
  input_hash: 1a7589b247f5dac245c79f35df98e8622cdd935f4cc8c32e0da43875549aa50d
---

# Allow collaborators to analyze data in Connected Sheets with delegated access

The blog announces that admins for select Google Workspace editions can allow users to delegate BigQuery access when using Connected Sheets. Once enabled by the admin, users with access to BigQuery data can delegate their credentials to collaborators to refresh or edit analysis as needed. The feature is OFF by default; for new connections users see a dialog requiring an explicit ON or OFF choice, and can optionally "sticky" the setting for all future connections. Gradual rollout began July 12, 2022.

## Practical use

Helps admins decide whether to enable delegated access in their organization and identify which editions support it; users can analyze large BigQuery datasets with familiar spreadsheet operations (formulas, charts, pivot tables) without knowing SQL.

## Evidence and limitations

Available only to Enterprise Essentials, Enterprise Standard, Enterprise Plus, Education Standard, and Education Plus; not available to Essentials, Business Starter/Standard/Plus, Education Fundamentals, Frontline, Nonprofits, or G Suite Basic and Business customers.

[Source](https://workspaceupdates.googleblog.com/2022/07/analyze-connected-sheets-data-with-delegated-access.html)
