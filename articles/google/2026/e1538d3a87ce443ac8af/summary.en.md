---
article_id: e1538d3a87ce443ac8af
source_content_hash: 6f5a0bdc4cbda1a2058e60bbf3675a4ab9c9f4b4a9b0c56006c4ac4d295edddb
source_summary_hash: 67be6dda343d19b221149bf2998de3ea253c77e3d3ace8b675de47821abf6314
generated_at: '2026-11-16T11:10:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: automatically upload these files to a new folder in the host's My Drive
  called
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:10:10+00:00'
  input_hash: 0453398db9fe0c7d3cdb7472144afec6a8faae2a899ee723f3f6f182287d3441
---

# Google Meet Now Organizes Meeting Notes, Transcripts, and Recordings in Google Drive

The blog describes improvements to how Google Meet organizes meeting files in Google Drive: after a meeting, notes, transcripts, and recordings are automatically uploaded to a new "Google Meet" folder in the host's My Drive and organized into per-meeting subfolders (instances of a recurring meeting share one folder); attendees with access will also see shortcuts to these source files in their own "Google Meet" folders. Previously, files were only uploaded to the host's My Drive and not organized by meeting.

## Practical use

Users and team members can more easily locate meeting notes, transcripts, and recordings by meeting, without digging through inboxes or manual organization; admins can use this to plan document structures.

## Evidence and limitations

Available to all Google Workspace customers; the existing "Meet Recordings" folder will be automatically renamed "Legacy Meet Recordings" and moved under the new structure, so admins should audit API scripts and automated workflows relying on specific folder names or IDs; both folders may briefly coexist during the transition.

[Source](https://workspaceupdates.googleblog.com/2026/07/google-meet-now-organizes-your-meeting-notes-transcripts-and-recordings-in-your-Google-Drive.html)
