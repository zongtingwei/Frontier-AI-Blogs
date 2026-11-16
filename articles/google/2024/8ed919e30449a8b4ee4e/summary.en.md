---
article_id: 8ed919e30449a8b4ee4e
source_content_hash: 681de8bf7a12bd7712cdffedcbcc3b4defe9cac75d120c78961bef0b686edaca
source_summary_hash: a765c96130ce84f3fd2548f5b70ffbea05990e6ebc4fe1de1124c1fca7767f6b
generated_at: '2026-11-16T12:44:49+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The new scope grants app access to read and download files from a user’s
  drive that were created or edited by Google Meet
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:49+00:00'
  input_hash: b7b5ed1a283b4d7af569f9a48367d11eb62c00be2fcd77dc02fec1d0e8818616
---

# New Drive API OAuth Scope for Google Meet Artifacts

The Google Drive API adds the drive.meet.readonly OAuth scope. It lets an application read and download files in a user’s Drive that were created or edited by Google Meet, including meeting transcripts, notes, recordings, and more. The granular authorization is intended to avoid provisioning broader Drive access than necessary.

## Practical use

Developers can use this scope when building applications that process meeting archives, transcripts, or recordings, while administrators and developers configure the OAuth consent screen and API scopes.

## Evidence and limitations

The scope covers files created or edited by Google Meet; the source does not say that it is limited to files newly created by Meet, nor does it describe access to other Drive files. Feature visibility uses an extended rollout that may take longer than 15 days.

[Source](https://workspaceupdates.googleblog.com/2024/07/access-google-meet-artificats-with-new-drive-api-oauth-scope.html)
