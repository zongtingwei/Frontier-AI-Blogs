# Introducing Codex

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-16

OpenAI announced Codex as a research preview: a cloud-based software engineering agent that can handle many tasks in parallel, powered by codex-1, an o3 variant optimized for software engineering and trained with reinforcement learning on real coding tasks. It can write features, fix bugs, answer codebase questions, and submit pull requests for review; each task runs in an isolated sandbox preloaded with the repository, tasks are assigned via Code/Ask in the ChatGPT sidebar, typically take 1–30 minutes, and results include terminal logs and test output citations that can be further edited, turned into GitHub PRs, or integrated locally. An AGENTS.md file guides repo navigation, test commands, and project conventions; at launch it was available to Pro, Enterprise, and Business users with internet access disabled during execution (limited to preinstalled dependencies via GitHub repos and setup scripts), and codex-mini-latest, an optimized o4-mini, became the default Codex CLI model priced at $1.50 per million input tokens and $6 per million output tokens, with a 75% prompt-caching discount.

## Practical use

Documents how Codex worked at the time, environment configuration (AGENTS.md, setup scripts), availability and pricing, plus official advice: assign multiple agents well-scoped tasks and have humans review and verify all generated code before integrating and executing it.

## Evidence and limitations

This is a May 2025 launch post officially flagged as outdated (a June 3 update added Plus-user access and an optional internet mode; check the changelog and docs). It was a research preview lacking frontend image input and mid-task steering; 23 SWE-Bench Verified samples were excluded due to internal infrastructure, and early use cases (Cisco, Temporal, Superhuman, Kodiak) are partner self-reported results.

[Source](https://openai.com/index/introducing-codex)
