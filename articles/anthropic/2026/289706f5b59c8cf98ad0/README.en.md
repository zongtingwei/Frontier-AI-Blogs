# Compliance API access to cloud-based Cowork session transcripts

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-03

Cowork sessions started on claude.ai web or mobile became available through the Compliance API, allowing Claude Enterprise organizations to include them in audit processes as a beta capability. GET /v1/compliance/apps/sessions/remote lists sessions, while the messages endpoint with a session_id returns one transcript; an existing Compliance Access Key works with the read:compliance_user_data scope.

## Practical use

Compliance teams can use their existing access key to retrieve eligible Cowork sessions and individual transcripts, extending audit coverage to web and mobile activity.

## Evidence and limitations

The announcement explicitly covers only sessions started on web or mobile and was a beta for Claude Enterprise organizations. It does not specify retention periods, retrieval latency, or coverage of sessions from other sources.

[Source](https://claude.com/changelog/compliance-api-cowork-cloud-sessions)
