# Claude 3.7 Sonnet and Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-24

Anthropic announced Claude 3.7 Sonnet, described at the time as the first hybrid reasoning model on the market, which can switch between standard mode and extended thinking mode; API users can control thinking duration via a thinking budget of up to 128K output tokens, at $3 per million input tokens and $15 per million output tokens. The company reported 63.7% on SWE-bench Verified with a minimal scaffold (489-task subset) and 70.3% with a high-compute scaffold, and launched Claude Code, a command-line agentic coding tool, as a limited research preview. Anthropic also claimed a 45% reduction in unnecessary refusals compared with the previous model.

## Practical use

Readers can learn the hybrid reasoning design, thinking budget control, pricing and platform availability, plus the SWE-bench and TAU-bench scaffold details and the list of 11 test cases excluded due to infrastructure failures, useful for reproducing or comparing evaluation setups.

## Evidence and limitations

Performance figures and customer quotes are Anthropic-reported or early tester feedback, and the high SWE-bench score relies on additional compute such as parallel sampling and a scoring model. Claude Code was a limited research preview at the time, so its described functionality reflects only the launch state.

[Source](https://www.anthropic.com/news/claude-3-7-sonnet)
