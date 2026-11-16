# Additional details on the legacy Google Drive desktop sync client shutdown on May 12

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-05-07

The blog details the shutdown of the legacy Drive desktop sync client (Google Drive for Mac/PC) starting May 12, 2018. G Suite organizations should transition to Drive File Stream, and non-G Suite users to Backup and Sync. The shutdown is gradual and may take weeks to reach all organizations, but file updates may stop syncing after May 12, so upgrading before then is recommended. After shutdown, the local Google Drive folder is not deleted but stops syncing; Drive File Stream will rename the old folder with an appended (Not Syncing) label (localized per language) and show a dialog. Official guidance warns that deleting the old folder requires caution since it may contain unsynced content, and admins should educate users to use Drive File Stream.

## Practical use

Gives admins the shutdown timeline, migration options, default old-folder paths (Windows and macOS), and considerations for automated folder cleanup.

## Evidence and limitations

This is a May 2018 shutdown announcement describing client names and behaviors at the time; current products have different versions and naming.

[Source](https://workspaceupdates.googleblog.com/2018/05/important-additional-information-about.html)
