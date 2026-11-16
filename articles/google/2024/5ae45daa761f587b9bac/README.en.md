# Google Chat API Data Import Is Generally Available

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-03-13

Google Workspace developers and administrators can now use the Google Chat API to import data from other messaging platforms into Google Chat. Import-mode spaces support messages, attachments, reactions, memberships, and spaces as REST resources, can preserve historical creation times, remain hidden from end users, and suppress notifications during the import. Historical memberships must be imported while the space is in import mode; other source-platform memberships must be created afterward.

## Practical use

During a migration to Google Chat, teams can import historical messages and related resources in a controlled workflow while preserving time context and reducing user disruption. Developers can build migration apps and administrators can plan a transition from another platform.

## Evidence and limitations

Members must be users in the same domain, and only SpaceType.SPACE is supported. Historical memberships cannot be added after import mode ends, while other source memberships must be created afterward. The post describes the API workflow and availability, not an independent evaluation of migration completeness or outcomes.

[Source](https://workspaceupdates.googleblog.com/2024/03/import-data-from-other-messaging-platforms-with-google-chat-api.html)
