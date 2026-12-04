# Manage Claude Enterprise Members with the Admin API

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-14

The blog introduced a beta Admin API for every Claude Enterprise organization, allowing IT to onboard and offboard people from its own systems. It supported listing members, finding one by email, changing roles, removing members, sending and withdrawing invitations, managing groups and memberships, and reading custom roles.

## Practical use

It enables organizations to connect Claude Enterprise member, invitation, and group administration to existing identity-management or automation workflows.

## Evidence and limitations

The API was in beta and limited to Enterprise organizations, and custom roles were read-only. Group and custom-role requests required the anthropic-beta: ce-user-management-2026-07-13 header, while member and invitation requests required no beta header.

[Source](https://claude.com/changelog/admin-api-enterprise-user-management)
