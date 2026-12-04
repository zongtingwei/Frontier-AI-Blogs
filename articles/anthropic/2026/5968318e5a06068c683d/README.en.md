# Message Threads Avoid Resending Full Conversations

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-02

The changelog introduced message threads: the first request sends the full conversation and starts a thread, while later requests send only new messages and the previous response ID. They were on by default for most Claude Code users, and Anthropic reported an approximately 35% reduction in median time to first token for Claude Code requests with 500K to 1M tokens. Custom requests required the thread parameter and the message-threads-2026-08-12 beta header, and the feature was in public beta on the listed API and cloud platforms.

## Practical use

Long-conversation applications can use this design to reduce repeated transmission, with clear guidance on the required parameter, response ID, and beta header.

## Evidence and limitations

The 35% figure is a median for a specific token range, not a guarantee for every request. A thread expired five minutes after its last request and was deleted within one hour of last use. The public beta covered the Claude API, Claude Platform on AWS, Anthropic-managed Claude Models on Google Cloud, and Claude in Microsoft Foundry.

[Source](https://claude.com/changelog/message-threads)
