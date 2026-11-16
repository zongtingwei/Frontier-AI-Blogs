# New Drive API OAuth Scope for Google Meet Artifacts

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-07-11

The Google Drive API adds the drive.meet.readonly OAuth scope. It lets an application read and download files in a user’s Drive that were created or edited by Google Meet, including meeting transcripts, notes, recordings, and more. The granular authorization is intended to avoid provisioning broader Drive access than necessary.

## Practical use

Developers can use this scope when building applications that process meeting archives, transcripts, or recordings, while administrators and developers configure the OAuth consent screen and API scopes.

## Evidence and limitations

The scope covers files created or edited by Google Meet; the source does not say that it is limited to files newly created by Meet, nor does it describe access to other Drive files. Feature visibility uses an extended rollout that may take longer than 15 days.

[Source](https://workspaceupdates.googleblog.com/2024/07/access-google-meet-artificats-with-new-drive-api-oauth-scope.html)
