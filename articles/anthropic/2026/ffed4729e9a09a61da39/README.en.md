# Admin API now returns Claude Academy enrollments

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

The blog announces a new read-only Admin API endpoint, GET /v1/organizations/academy/enrollments, letting organizations' own software read nearly the same enrollment records as the Claude Academy Org report page. Organization primary owners must create an Admin API key with the read:academy permission; the key does not expire and is not tied to an individual. Each record shows a last-changed timestamp, reflecting when learners started or exited courses.

## Practical use

Enterprise admins can integrate Academy enrollment data into their own systems for automated reading and syncing without manual logins.

## Evidence and limitations

The feature was generally available for Enterprise plans at the time and is read-only; availability for other plans was not stated in the blog.

[Source](https://claude.com/changelog/academy-enrollments-in-the-admin-api)
