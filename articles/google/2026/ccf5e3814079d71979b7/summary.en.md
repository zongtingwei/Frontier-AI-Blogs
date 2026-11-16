---
article_id: ccf5e3814079d71979b7
source_content_hash: 1be417af4287f499ce3e31fcd8bff68fe2c0933d17392ffee7743c5b6b54d760
source_summary_hash: 33e47d8005941228e93a73b6f82f12c60b34cc5e436c66b59ef7e49cf59b169f
generated_at: '2026-11-16T11:31:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: as the content in your Drive files evolves, the information within
  the notebook updates automatically to match.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:42+00:00'
  input_hash: f176d3c1e2f22f0ad7fd2f1ac880cf8a3ec94bb2fd2478bc25f83415eebe4c03
---

# NotebookLM introduces automatic syncing of Google Drive sources

The blog introduced automatic syncing of Google Drive sources in NotebookLM: changes to imported Docs, Sheets, or Slides files previously required manual updates, while the new mechanism would update notebook information automatically. If a user lost access to a file, the source would become unusable but retain a link for requesting access; files deleted from Drive would also be removed from the notebook. An extended rollout was scheduled to begin on May 26, 2026, with feature visibility potentially taking more than 15 days.

## Practical use

The feature supports analysis and organization of continually updated documents by reducing manual syncing and reflecting file permissions and deletions in source availability.

## Evidence and limitations

There were no separate administrator controls or end-user settings for this feature. The announcement covered all Workspace customers and personal Google account users with access to NotebookLM. It did not specify syncing latency or provide validation of generated-answer accuracy.

[Source](https://workspaceupdates.googleblog.com/2026/05/keep-your-sources-up-to-date-with-automatic-Drive-syncing-in-NotebookLM.html)
