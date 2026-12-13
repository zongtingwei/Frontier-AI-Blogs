# The "think" tool: Enabling Claude to stop and think in complex tool use situations

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-20

Anthropic's blog introduces the "think" tool for Claude, which inserts a dedicated thinking step during response generation to check whether needed information is complete in long tool-call chains and policy-heavy environments. On τ-bench's airline domain, the tool with an optimized prompt achieved pass^1 of 0.570 versus a 0.370 baseline (a 54% relative improvement); in the retail domain it was 0.812 versus 0.783. In SWE-bench experiments it delivered an average 1.6% improvement (Welch's t-test p < .001), and at the time the blog recommended preferring extended thinking for most use cases.

## Practical use

Developers can learn the tool's appropriate use cases (analyzing tool outputs, policy compliance, sequential decision-making) versus unsuitable ones (non-sequential calls, simple instruction following), plus implementation practices such as putting complex instructions in the system prompt with domain-specific examples.

## Evidence and limitations

The data come from τ-bench and SWE-bench evaluations and the company's self-reported experiments, and apply to complex sequential tool calling; the SWE-bench experiments had asymmetric sample sizes (n=30 vs n=144). Conclusions are based on Claude 3.7 Sonnet, and the blog already recommended using extended thinking instead for most situations.

[Source](https://www.anthropic.com/research/claude-think-tool)
