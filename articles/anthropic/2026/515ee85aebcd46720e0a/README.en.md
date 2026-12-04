# Self-serve activation for the Compliance API

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-05

Admins of eligible standalone Claude API or Claude Platform on AWS organizations could enable the generally available Compliance API themselves from the Compliance page in Claude Console, without contacting their Anthropic account team. Activation took effect immediately and also enabled audit logging; a new Admin API key then had to be created on the Claude API because only keys created after activation could read the Activity Feed.

## Practical use

It lets administrators configure the compliance interface and audit logging themselves and clarifies the required key-creation sequence for reading activity records.

## Evidence and limitations

Self-serve activation was restricted to eligible organizations of the specified types. Reading chats, files, and projects also required a Claude Enterprise organization, and the eligibility review process is not explained.

[Source](https://claude.com/changelog/compliance-api-self-serve)
