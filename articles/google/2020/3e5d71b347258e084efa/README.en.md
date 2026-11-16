# Support for Multiple Exchange Endpoints on Google Calendar

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-11-17

Google Calendar Calendar Interop added support for multiple Microsoft Exchange endpoints, allowing users to view availability across multiple Exchange environments. Organizations can add extra Exchange server endpoints for subsidiaries or trusted external partners, and each endpoint must use a unique domain. After an additional endpoint is added, end users should generally see availability within a few hours.

## Practical use

Useful for organizations with multiple Exchange environments, subsidiaries, or external partners that need shared cross-environment availability.

## Evidence and limitations

Administrators must configure endpoints in the Admin console under Calendar Interop management, and each endpoint requires a unique domain. The source does not specify maximum synchronization delays or limits for more complex topologies.

[Source](https://workspaceupdates.googleblog.com/2020/11/support-for-multiple-exchange-endpoints.html)
