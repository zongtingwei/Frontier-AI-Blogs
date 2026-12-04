# The Compliance API Returns Claude Tag Sessions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-03

The post says the Compliance API's remote session endpoints returned transcripts of Claude Tag sessions started in Slack, in beta for Claude Enterprise organizations, including sessions on a self-hosted runner pool. This allowed material handed to Claude in Slack to join chats and Cowork sessions in the same compliance review. An existing Compliance Access Key with the read:compliance_user_data scope was sufficient, with nothing else to enable. Sessions started by a mention belonged to Claude's agent rather than a person, so lists filtered by user_ids[] omitted them.

## Practical use

Compliance teams can include Slack interactions in their existing review process and account for the limits of user-based filtering.

## Evidence and limitations

The feature was in beta for Claude Enterprise. Mention-initiated sessions were excluded from user_ids[] filtered lists and therefore required separate consideration during retrieval.

[Source](https://claude.com/changelog/compliance-api-claude-tag)
