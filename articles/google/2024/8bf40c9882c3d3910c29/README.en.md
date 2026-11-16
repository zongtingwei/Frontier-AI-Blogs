# Adding audit logs for Gemini for Google Workspace activity

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-10

The blog announces that admins can now see new audit logs in Google Drive for activity triggered by Gemini for Google Workspace. For example, when Gemini accesses data from a set of files in response to a user query, an 'item content accessed' event is generated for each accessed file in the Drive log events. The feature is on by default, with relevant events appearing in logs automatically and no admin action required.

## Practical use

Administrators gain transparency into how Gemini for Google Workspace and Gemini apps leverage Drive content, providing granular visibility for security and compliance.

## Evidence and limitations

The logs focus on instances where Gemini accesses Drive files on behalf of users; the ability to run a search depends on the Google Workspace edition, administrative privileges, and the data source, though searches can be run on all users regardless of their edition.

[Source](https://workspaceupdates.googleblog.com/2024/06/adding-audit-logs-for-gemini-for-google-workspace-activity.html)
