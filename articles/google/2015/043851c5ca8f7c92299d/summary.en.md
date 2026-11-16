---
article_id: 043851c5ca8f7c92299d
source_content_hash: d69fe1d44558e000840453af1dc60fac65aec0895deb569cac0db51c76a9b0a9
source_summary_hash: fb5afc68702e5f789f63310c000a17f66286f4d78ce4f65a128462cace2dec7b
generated_at: '2026-11-16T12:44:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Links to Drive folder and page URLs containing hash marks will continue
  to work indefinitely
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:55+00:00'
  input_hash: 90aa0f6e660c7ed4b8de5d8b7141b5283c76edd03ed3f43075e4f85becfcbfad
---

# Changes to Drive Folder and Page URL Structure

To improve overall performance, Google Drive moved from hash marks (#) to the HTML5 History API, so folder and page URLs no longer contain #, e.g. /drive/#folders/ABC becomes /drive/folders/ABC. Links containing hash marks would continue to work indefinitely, but the change could affect admins or employees who parse Drive URLs for the '#' symbol or use Chrome extensions relying on old-style URLs.

## Practical use

Admins and developers can check whether scripts parsing Drive URLs or extensions relying on old-style URLs need modification.

## Evidence and limitations

A 2015 change note; live on Rapid release domains with Scheduled release planned for June 9, and compatibility statements reflect that time.

[Source](https://workspaceupdates.googleblog.com/2015/05/changes-to-drive-folder-and-page-url.html)
