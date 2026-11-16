# Google Groups announces stricter internal and external membership classifications

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-23

The blog announced stricter Google Groups membership classifications: groups with “Allow members outside your organization” disabled would contain only organizational members, ending exceptions involving administrator additions, nested external groups, or existing external members. Affected groups already containing external members would automatically become external groups, with only administrators allowed to add external users. APIs created internal groups by default, and adding external members to them would produce errors after the change; the announcement recommended script updates and stated that enforcement would begin no earlier than May 15, 2026.

## Practical use

Provides migration guidance for administrators auditing groups with external members and automation scripts, including advance changes to target group settings through the Groups Settings API.

## Evidence and limitations

This was an announcement of a planned change for all Workspace customers, without confirmation of an actual launch date. Its scope included Groups and its use in Gmail, Chat, and Calendar, the Admin console, and related APIs; full change details were deferred to a separate linked document.

[Source](https://workspaceupdates.googleblog.com/2026/02/new-internal-and-external-membership-classifications.html)
