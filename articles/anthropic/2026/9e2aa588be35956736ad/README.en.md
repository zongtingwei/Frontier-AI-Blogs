# How Anthropic's cybersecurity team built a threat detection platform with Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-12

Anthropic's security team used Claude Code to build CLUE, which pulls in context from logs, Slack, internal documents, and code for alert triage and natural-language investigation, orchestrating subagents to run parallel queries and produce auditable summaries. The team reports that false alerts dropped from roughly one-third to 7%, and that over 30 days CLUE executed about 12,000 queries and 27,000 tool calls, estimated to correspond to 1,870 hours of manual work. The article acknowledges that measurement mechanisms for detection accuracy and human-AI complementarity are still being established.

## Practical use

Offers security operations teams design references for connecting internal business context, enriching alerts automatically, preserving investigation trails, and restricting tool and data permissions.

## Evidence and limitations

Results come from Anthropic's internal deployment and the manual-hours figure is an estimate; the full false-positive methodology, missed-detection rate, and independent evaluation are not disclosed, and proactive threat hunting and multi-strategy investigation remain planned or experimental.

[Source](https://claude.com/resources/articles/how-anthropic-uses-claude-cybersecurity)
