# Messages API Request Limit Increased to 128 MB

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-28

The blog announced that requests to the Messages API and Token Counting API on the native Claude API could be up to 128 MB, increased from 32 MB. Long agent conversations and requests containing many images or documents were therefore less likely to require trimming first. Requests beyond the limit returned a 413 request_too_large error.

## Practical use

Developers can design long-conversation and multi-image or multi-document requests around the 128 MB limit and implement handling for the 413 error when it is exceeded.

## Evidence and limitations

The limit applies only to the native Claude API. Other platforms retain their original limits, ranging from 20 MB on Amazon Bedrock to 32 MB on Microsoft Foundry.

[Source](https://claude.com/changelog/messages-128mb)
