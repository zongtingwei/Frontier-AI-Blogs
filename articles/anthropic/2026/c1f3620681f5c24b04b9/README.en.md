# Sign a Claude Member Out Through the Admin API

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-05

The post says Claude Enterprise administrators could sign an organization member out of Claude with one Admin API call. POST /v1/organizations/users/{user_id}/sign_out ended sign-in sessions and trusted devices across every browser and device, along with the member's OAuth tokens for the organization. The member remained in the organization and could sign in again immediately, but the call did not terminate API keys, cloud sessions already running, or scheduled routines.

## Practical use

It supports rapid session termination when a laptop is lost or an account appears suspicious, while clarifying which credentials and processes require separate review.

## Evidence and limitations

The endpoint was in beta and required the admin-user-sign-out-2026-10-08 header. API keys, active cloud sessions, and scheduled routines had to be checked and handled separately.

[Source](https://claude.com/changelog/sign-out-everywhere)
