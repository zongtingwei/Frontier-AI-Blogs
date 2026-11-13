# Asana cuts model costs 76x in browser tests with GPT-6.1 Sol

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-09

The article describes Asana's browser agent experiments using GPT-6 Astra in Codex, optimizing the workflow by caching browsing history, increasing text retention, and batch-deleting screenshots. Across 144 tests of a fixed book-catalog collection task, optimized GPT-6.1 Sol had an average estimated model cost of $0.47 and took about four minutes. Relative to the original Model B production configuration, the company reported cost reduced to roughly 1/76 and about five times faster.

## Practical use

Provides reusable cost-optimization ideas: design history trimming together with cache hits, and use controlled-variable experiments to check cost, duration, and answer correctness simultaneously.

## Evidence and limitations

Results come from a corporate case with a task limited to collecting six fields for 32 books, each configuration repeated three times; the 76x figure combines workflow changes and model switching, the baseline included incomplete runs, and costs are estimated model costs only.

[Source](https://openai.com/index/asana-browser-agent)
