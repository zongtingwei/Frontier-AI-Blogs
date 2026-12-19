# CodeRabbit Improves Code Review Accuracy with OpenAI o3, o4-mini, and GPT-4.1

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-22

The post describes CodeRabbit's multi-step AI code review system: when a developer submits a pull request, the repository is cloned into a sandboxed environment, enriched with code history, linters, code graph analysis, and issue tickets, then reviewed through multiple recursive passes using OpenAI models. o4-mini and o3 handle reasoning-heavy tasks such as multi-line bugs, cross-file refactors, and architectural issues, while GPT-4.1, with its 1M token context window, handles review summaries, docstring generation, and routine QA checks; prompts are customized per customer's review requirements, security policies, and best practices. CodeRabbit reports a 50% increase in accurate suggestions after adopting o3, 25-50% faster PR merge cycles, 50% fewer production bugs, and a 20-60x ROI.

## Practical use

Shows the concrete architecture of an AI code review product: how different models are assigned reasoning versus long-context tasks, how customer-specific review standards are injected, and a new VS Code integration enabling in-editor real-time review.

## Evidence and limitations

The 4x speedup, halved bugs, and ROI figures are self-reported by CodeRabbit or its enterprise customers, and the blog provides no independent evaluation methodology. Benchmark comparisons against Sonnet 3.5 and Gemini lack published details, and results may not transfer to other settings.

[Source](https://openai.com/index/coderabbit)
