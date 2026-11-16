# Google Chat improves space creation with name deduplication and type settings

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-01-25

The blog says Google Chat will prevent users from creating or renaming a space to a name that already exists within the company domain. Spaces created through the Chat API will also be subject to this error beginning June 3, 2024. The updated creation flow lets users choose Collaboration or Announcements and then provides type-specific options such as adding members, sharing files, assigning tasks, managing permissions, and adding guidelines.

## Practical use

Teams can reduce confusion by using unique names and distinguish discussion spaces from one-way announcement spaces. Developers should handle the new duplicate-name error in Chat API apps before the stated deadline.

## Evidence and limitations

Existing spaces with duplicate names are not affected, and the blog states there is no admin control. Web rollout was staged across Rapid and Scheduled Release domains, while mobile availability was planned for the end of Q1 2024.

[Source](https://workspaceupdates.googleblog.com/2024/01/improving-space-creation-in-google-chat.html)
