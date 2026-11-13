# Inside Delight.ai's AI/ML team: Building internal tools with Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The interview describes Delight.ai using Claude Code to build a unified conversation debugger and automated regression testing tools that compare actual vs. expected behavior and batch-generate test conversations before release. The interviewee says consolidating previously scattered manual processes cut production-issue fix cycles from about a week to one or two days and roughly doubled weekly PR counts; the team also evaluates models per task and dynamically routes between Bedrock and the direct API for reliability.

## Practical use

Offers reusable debugging and release practices for customer-support agent teams: real-issue test sets, persona- and scenario-driven simulated conversations, customer QA acceptance, and multi-path routing for fault tolerance.

## Evidence and limitations

Time savings and PR growth are company-reported and cannot be attributed to the model alone, nor do they directly measure code quality or customer issue resolution. Fully autonomous improvement without human involvement, voice, and long-term memory remain future work.

[Source](https://claude.com/customers/delightai-qa)
