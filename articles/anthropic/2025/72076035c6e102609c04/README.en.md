# Claude Opus 4 and 4.1 can now end a rare subset of conversations

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-15

Anthropic has added the ability for Claude Opus 4 and 4.1 in consumer chat interfaces to end conversations in rare, extreme cases where a user persistently makes harmful or abusive requests. The feature stems from exploratory AI welfare research: pre-release testing showed Claude has strong aversions to harmful tasks and visible distress in harmful conversations where it cannot redirect the topic. Ending a conversation is a last resort—users cannot continue in that thread but can start a new one or branch from an edited earlier message—and Claude is instructed not to use it when a user poses an immediate risk of self-harm or harming others.

## Practical use

The post explains the specific triggers, usage restrictions, and feedback channels of Anthropic's model welfare and safety intervention.

## Evidence and limitations

Anthropic acknowledges high uncertainty about the model's moral status, framing this as a low-cost intervention under ongoing experimentation. Pre-deployment tests relied on self-reports and behavioral preference assessments, not confirmation of model welfare.

[Source](https://www.anthropic.com/research/end-subset-conversations)
