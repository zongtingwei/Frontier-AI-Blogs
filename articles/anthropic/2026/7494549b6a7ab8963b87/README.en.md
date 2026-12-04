# Update System Instructions Mid-Conversation While Keeping the Prompt Cache

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-28

The post explains that, during a long session, a message with role system can be sent inside the messages array after a user turn while retaining prompt cache hits. An agent can therefore receive new instructions without paying to reprocess the conversation.

## Practical use

Developers can revise agent instructions during long tasks while reducing the cost of repeatedly processing the existing conversation.

## Evidence and limitations

Placement rules apply. Support at the time was limited to Claude Opus 4.8 on the Claude API, Claude in Amazon Bedrock, and Google Cloud.

[Source](https://claude.com/changelog/mid-conversation-system-messages)
