# A Twilio PM on building a self-learning development platform with Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Michael Carpenter, Director of Product for Twilio Programmable Voice, independently built Feature Factory with Claude Code in 51 days: a self-learning system that turns ideas into specs, tests, code, and docs via a subagent pipeline (architect, spec, test, develop, review, document). Hooks capture error experience and custom skills accumulate domain knowledge; a self-service IVR reportedly shrank from multiple iterations to about 5 minutes, and an AI voice ordering agent to about 10 minutes. He uses a four-tier risk model (fully automated read-only queries up to never autonomous for resource deletion) and packages accumulated knowledge as a Claude Code plugin.

## Practical use

Shows how a single person in a non-engineering role can organize production-grade development with Claude Code, including CLAUDE.md conventions, knowledge-capture flywheel design, risk-tiered authorization, phased transition from manual approval to headless runs, and the practice of prompt fixes before adding infrastructure.

## Evidence and limitations

The content is a Twilio customer Q&A and personal self-report; efficiency figures (5-minute IVR, 10-minute voice agent, 1000+ commits in 90 days) are self-reported and unverified. Its domain knowledge and plugin effectiveness are based on the Twilio platform and may not apply elsewhere.

[Source](https://claude.com/customers/twilio-qa)
