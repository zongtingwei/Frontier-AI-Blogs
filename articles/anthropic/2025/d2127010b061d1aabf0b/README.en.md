# The "think" tool: Enabling Claude to stop and think in complex tool use situations

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-20

The article examines adding a "think" tool to Claude 3.7 Sonnet so it can, during multi-step tool use, analyze new information, check rules, and decide next actions. In Anthropic's official τ-bench evaluation, the airline domain's single-attempt success metric rose from 0.370 to 0.570 when the tool was combined with an optimized prompt, while the retail domain rose from 0.783 to 0.812 with just the tool added. A later update to the page notes that extended thinking has since improved, and recommends using that feature for most scenarios.

## Practical use

Offers a design reference for giving agents a way to check information and rules between actions, and explains that consistency should be measured with pass^k (all trials succeeding) rather than pass@k (at least one success).

## Evidence and limitations

Gains depend on model, domain, and prompt setup, and the tool adds prompt and output tokens; the original text found no benefit from simple instructions or non-sequential calls, and the page's updated guidance means the historical "think" approach should not be taken at face value.

[Source](https://www.anthropic.com/research/claude-think-tool)
