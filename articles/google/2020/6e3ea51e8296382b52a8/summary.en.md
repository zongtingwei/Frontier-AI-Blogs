---
article_id: 6e3ea51e8296382b52a8
source_content_hash: cf9a72fecd5ef8dad1e35f9c953c85d79cf5e875013ba3b03208c571e6de12bb
source_summary_hash: ab34152368f680f08cf84e75c711bdc6d3ba1963d21bd592a55112724710ba39
generated_at: '2026-11-16T12:48:22+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: You can now add and remove content restrictions via the Drive API
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:22+00:00'
  input_hash: 8b764b1c20e9497a525fd4cf2131b06cdd999979ecd1e4ba94c1164b12f4bfac
---

# Lock Files with the Google Drive API

The Google Drive API added the ContentRestriction API, allowing content restrictions to be added to or removed from any file type in Drive. A locked file cannot have its content, title, or comments changed; users with at least editor access can add or remove restrictions through the API, and can remove them in Drive on the web.

## Practical use

The feature can freeze authoritative document versions, prevent changes during workflows or automation, and pause activity during reviews or audits.

## Evidence and limitations

At least editor access is required. The blog described availability at that time for the listed Workspace and G Suite customer editions; the exact permission and edition scope follows the source.

[Source](https://workspaceupdates.googleblog.com/2020/10/lock-files-using-the-google-drive-api.html)
