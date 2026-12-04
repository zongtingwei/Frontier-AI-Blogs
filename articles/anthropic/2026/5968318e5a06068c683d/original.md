# Agents no longer have to resend the whole conversation on every turn

Source: https://claude.com/changelog/message-threads

With message threads, the first request now includes the full conversation and starts a `thread`, and each one after that sends just the new messages and the ID of the previous response.

Message threads are on by default for most Claude Code users, and in Claude Code, requests with 500K to 1M tokens see median time to first token drop by about 35%. To use them in your own requests, add the `thread` parameter and the `message-threads-2026-08-12` beta header.

A `thread` expires 5 minutes after its last request and is deleted within 1 hour of its last use. Message threads are in public beta on the Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), and Claude in Microsoft Foundry.
