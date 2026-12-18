# Asana cuts model costs 76x in browser tests with GPT-6.1 Sol

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-09

Asana's StackAI CTO Frank Hidalgo used GPT-6 Astra in Codex to investigate and optimize its browser agent workflow, comparing GPT-6.1 Sol with three other frontier models across 144 test runs. Optimizations included extending caching to browsing history, expanding retained history text to 480,000 characters, and deleting screenshots in batches (accumulating to 20 and keeping only the most recent) rather than step by step. The optimized GPT-6.1 Sol workflow averaged an estimated $0.47 in model costs and about four minutes per run—76x cheaper and 5x faster than the original production Model B (at least $36.21 and about 22.5 minutes), with all runs completing tasks and producing correct answers.

## Practical use

Shows how caching history, adjusting screenshot deletion strategy, and enlarging the history budget can cut browser agent inference costs and improve success rates: GPT-6.1 Sol's correct-answer runs rose from 3 of 18 to all 18 with the larger history budget. The article also demonstrates a process of using AI agents to refactor code in parallel, run experiments, and record reviews via the Command platform, useful as a reference for teams running similar model and workflow comparisons.

## Evidence and limitations

Costs and speed are estimates and averages (3 runs per configuration), and the baseline includes unfinished runs that hit the step limit, making its average only a lower bound. Testing used a single task (collecting 6 fields for each of 32 books from a public demo catalog), results reflect the test environment at the time and may not generalize to all workloads. The research is company-reported and was published in full on Asana's and StackAI's blogs; this is an official blog report.

[Source](https://openai.com/index/asana-browser-agent)
