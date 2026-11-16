# Access Google Meet artifacts with a new Google Drive API scope

Source: https://workspaceupdates.googleblog.com/2024/07/access-google-meet-artificats-with-new-drive-api-oauth-scope.html

### What’s changing

We’re introducing a new OAuth scope for the Drive API: **drive.meet.readonly**. The new scope grants app access to read and download files from a user’s drive that were created or edited by Google Meet — this includes meeting transcripts, notes, recordings, and more. This granular level of authorization helps ensure Drive access is not provisioned too broadly and only the necessary files can be accessed.

### Getting started

- **Admins and Developers**: Use our Developer Documentation to learn more about [configuring the OAuth consent screen and choosing scopes](https://developers.google.com/workspace/guides/configure-oauth-consent) and [Drive API scopes](https://developers.google.com/drive/api/guides/api-specific-auth).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on July 11, 2024

### Availability

- The [Google Drive API](https://developers.google.com/drive/api/guides/about-sdk) is available for all Google Workspace customers
