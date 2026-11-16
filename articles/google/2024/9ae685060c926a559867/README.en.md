# Google Picker Will Add a Method to Preselect Drive Files

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-11-21

The blog introduces setFileIds(fileIds) for the Google Picker API’s Class DocsView. Developers can pass in a FileId that a user has already provided, present a picker already navigated to the specified files, and prompt directly for OAuth access to those files, shortening consent and preserving application flow.

## Practical use

Useful for chat interfaces and other applications that already have file IDs and want to avoid repeated Drive browsing and selection.

## Evidence and limitations

This is a developer API update with no admin control or end-user setting. The stated full rollout began January 20, 2025, for Google Workspace customers and Workspace Individual subscribers.

[Source](https://workspaceupdates.googleblog.com/2024/11/new-file-picker-method-for-pre-selecting-google-drive-files.html)
