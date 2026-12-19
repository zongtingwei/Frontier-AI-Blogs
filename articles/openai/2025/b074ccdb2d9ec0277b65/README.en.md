# Introducing ChatGPT agent: bridging research and action

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-17

OpenAI introduced ChatGPT agent, a unified agentic system combining Operator's web interaction, deep research's information synthesis, and conversational abilities. It runs tools on a virtual computer, including a visual browser, text browser, terminal, and API access, to complete end-to-end tasks. OpenAI-reported benchmarks include 41.6 pass@1 on Humanity's Last Exam (44.4 with 8 parallel rollouts), 27.4% on FrontierMath, 68.9% on BrowseComp, 45.5% on SpreadsheetBench for direct spreadsheet editing (vs 20.0% for Copilot in Excel), and clear gains over deep research and o3 on an internal investment banking modeling benchmark. The feature launches first for Pro, Plus, and Team users, with 400 messages/month for Pro and 40/month for other paid users.

## Practical use

Explains how to enable agent mode (via the tools dropdown), the available tool combinations, connector logins and browser takeover, and interaction mechanisms such as interrupting tasks, taking over the browser, and scheduled repeats; the benchmark scores serve as a reference for the model's capabilities at the time.

## Evidence and limitations

Benchmark scores are self-reported by OpenAI; in FrontierMath, OpenAI exclusively held 237 of 290 private problems, tier 4 was excluded, and the agent had browser and terminal access while comparison models did not. The SpreadsheetBench environment (OSX/LibreOffice) differed from the benchmark authors' setup (Windows/Excel), possibly affecting scores. The blog states the product is early-stage, with slide generation in beta and format/export deviations, and OpenAI cautions that agentic systems carry higher overall risk, including prompt injection and sensitive data handling.

[Source](https://openai.com/index/introducing-chatgpt-agent)
