---
article_id: 361a21b3e59e0273180b
source_content_hash: d410f63af4e0222c0afe4c9b932ded740a2b7f1b914b01e63f153e282ce52ff0
source_summary_hash: 9b0f8a3300b9af58c7260ad0f46c7a9be6eca0c59056b941668c3fde4452cd82
generated_at: '2026-11-16T11:31:52+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When a document is in a partially approved state, collaborators can
  continue making edits
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:52+00:00'
  input_hash: 9d1d32faa070962313028a4ebe1821130a57ffc85b238ee83391e7e232ef184e
---

# Google Drive adds lightweight approvals that preserve decisions during editing

The blog introduced alignment approvals in Drive, allowing continued editing of partially approved documents without resetting recorded approval decisions. Users could enable the mode by unchecking "Require all approvers to review the same content" in the web request dialog; the default mode still reset pending approvals when content changed, and while approval remained pending, individual approvers could manually change their own approved status back to pending if later edits no longer met their expectations.

## Practical use

Supports collaborative documents that continue evolving without requiring strict content locking, preserving existing sign-offs while allowing approvers to reconsider subsequent changes.

## Evidence and limitations

Alignment approvals were off by default and had no separate administrator control; access depended on broader approval permissions and edition eligibility. Listed editions were Business Standard/Plus, Enterprise Starter/Standard/Plus, Education Plus, Enterprise Essentials/Essentials Plus, Nonprofits, and the Teaching and Learning add-on. Rapid Release rollout began June 2, 2026, taking up to 15 days; Scheduled Release was planned from June 15, taking one to three days.

[Source](https://workspaceupdates.googleblog.com/2026/06/request-lightweight-document-alignment-with approvals in Google Drive.html)
