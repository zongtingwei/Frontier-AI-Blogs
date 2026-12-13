# How Outtake built a cyber investigator on Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-22

Cybersecurity company Outtake describes how it built Recon Agent, an autonomous agent for investigating attack infrastructure, using Claude Code and the Agent SDK. Development proceeded in four phases: the team first performed real investigations themselves to define quality standards, prototyped in Claude Code, then migrated to the Agent SDK for low-level control over memory, context, and sessions, with automated evals in place from early on. Median agent sessions run 16 minutes and the longest reach about 2 hours; the company says it scanned over 20 million potential cyberattacks in 2025 and grew ARR 6x.

## Practical use

Offers concrete engineering lessons for building long-running autonomous agents: using the file system and bash to give agents improvisational recovery from failures, moving must-execute rules from prompts into the harness, converting manual post-mortems into automatically scored evals to speed development loops, and guarding against prompt injection via sandboxing and trust assessment at exit points.

## Evidence and limitations

The metrics (session lengths, scan volume, revenue growth) are company-reported by Outtake with no independent verification in the post. The case targets its specific cyber-investigation scenario, so the practices may not generalize to other agent types, and product links and evaluation claims are self-described and unverified.

[Source](https://claude.com/resources/articles/how-outtake-built-a-cyber-investigator-on-claude)
