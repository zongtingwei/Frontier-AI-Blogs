# Google Meet Now Organizes Meeting Notes, Transcripts, and Recordings in Google Drive

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-22

The blog describes improvements to how Google Meet organizes meeting files in Google Drive: after a meeting, notes, transcripts, and recordings are automatically uploaded to a new "Google Meet" folder in the host's My Drive and organized into per-meeting subfolders (instances of a recurring meeting share one folder); attendees with access will also see shortcuts to these source files in their own "Google Meet" folders. Previously, files were only uploaded to the host's My Drive and not organized by meeting.

## Practical use

Users and team members can more easily locate meeting notes, transcripts, and recordings by meeting, without digging through inboxes or manual organization; admins can use this to plan document structures.

## Evidence and limitations

Available to all Google Workspace customers; the existing "Meet Recordings" folder will be automatically renamed "Legacy Meet Recordings" and moved under the new structure, so admins should audit API scripts and automated workflows relying on specific folder names or IDs; both folders may briefly coexist during the transition.

[Source](https://workspaceupdates.googleblog.com/2026/07/google-meet-now-organizes-your-meeting-notes-transcripts-and-recordings-in-your-Google-Drive.html)
