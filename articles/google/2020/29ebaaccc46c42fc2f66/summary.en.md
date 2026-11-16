---
article_id: 29ebaaccc46c42fc2f66
source_content_hash: bbfc1feb4bb4549289de798a576adbd68e9e6587552f4287b5cc1b767ce98818
source_summary_hash: 6f5bbacb90a40bb5b667652aa0df575fbec6057569af9a40d40e049a362596f1
generated_at: '2026-11-16T12:48:02+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Shortcuts simplified file and folder structures in Drive by creating
  pointers to items
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:02+00:00'
  input_hash: e3f42e53a7c3e6398d3dd85b9663192efadd0fb30b0012e4c82cc0a8fca89ed6
---

# Google Drive expands shortcuts and improves file placement

The blog describes changes that stop some actions from creating multiple file locations: Shift+Z on files creates shortcuts, and ownership transfers either preserve the existing location or move the file to the new owner’s My Drive when necessary. Google also planned an automatic 2021 migration that would keep one location, replace other locations with shortcuts, and place files whose last location was removed in the owner’s My Drive.

## Practical use

Useful for standardizing shared Drive structures, reducing duplicate locations and apparently lost files, and preparing automation that depends on Drive API shortcut behavior.

## Evidence and limitations

The multi-location migration had not started and was planned for 2021 with advance notice; an automatic heuristic would determine locations. The described behavior and API timing reflect the 2020 announcement and may not represent current behavior.

[Source](https://workspaceupdates.googleblog.com/2020/08/expanding-shortcuts-google-drive.html)
