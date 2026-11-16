# Important Changes to Less Secure App and Account Recovery Settings

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-03-11

The blog describes an updated Admin console interface for less secure app (LSA) and account recovery (AR) settings, along with migration to a new group-based policy system. Existing group-based policies would generally be migrated automatically; a small number of organizations using such policies at child-OU levels could be affected and would receive email instructions from Google.

## Practical use

Admins could manage multiple group policies in a more discoverable interface and use groups exclusively for these settings, reducing clicks and OU-based exception handling.

## Evidence and limitations

This is a 2020 official report. The blog says the migration had no functional impact for most customers, while child-OU group-policy cases could differ. Rollout was gradual, and exact migration outcomes depended on administrator notification.

[Source](https://workspaceupdates.googleblog.com/2020/03/lsa-account-recovery-settings-changes.html)
