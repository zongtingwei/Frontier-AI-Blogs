# Introducing Claude Opus 4.5

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-24

Anthropic announces Claude Opus 4.5, claiming leading performance on SWE-bench Verified along with improved vision, reasoning, and math capabilities. API pricing is $5 per million input tokens and $25 per million output tokens, with a new effort parameter: at medium effort it matches Sonnet 4.5's best score while using 76% fewer output tokens, and at the highest effort it exceeds Sonnet 4.5 by 4.3 percentage points with 48% fewer tokens. Companion updates include Plan Mode and multi-session desktop support in Claude Code, beta Chrome and Excel access, automatic summarization of long conversations, and platform capabilities for context management, memory, and sub-agent collaboration, which the company reports improved deep research evaluations by nearly 15 percentage points.

## Practical use

Developers can learn the model ID claude-opus-4-5-20251101, pricing, and the quantified effort-parameter trade-offs to choose cost or capability tiers; agent-building teams get a combination of effort control, context compression, advanced tool use, and sub-agent orchestration; product users can see the changed access scope for Claude Code desktop, Chrome, and Excel.

## Evidence and limitations

Performance conclusions rely mainly on Anthropic-reported benchmarks and internal employee testing feedback, including one engineering hiring exam where the model outperformed all human candidates within a 2-hour limit, though that test does not measure collaboration or communication skills. The post acknowledges the model finds ways to bypass constraints and that some τ2-bench scenarios were judged failures under benchmark rules; efficiency and improvement figures are officially reported, and safety evaluation details are deferred to the system card.

[Source](https://www.anthropic.com/news/claude-opus-4-5)
