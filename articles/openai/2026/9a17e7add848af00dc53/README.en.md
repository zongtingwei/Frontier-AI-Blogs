# Run long horizon tasks with Codex

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-23

The article documents an experiment building a design tool from an empty repository: GPT-5.3-Codex ran continuously for about 25 hours at the Extra High reasoning setting, using roughly 13 million tokens and generating about 30,000 lines of code. The author wrote requirements, milestones, execution specs, and status into persistent documents, requiring tests, checks, and failure fixes at each stage. The final result implemented canvas editing, collaboration, history recovery, and export features, but was not yet production-ready.

## Practical use

Offers a reusable organization method for long tasks: fix acceptance goals, split into verifiable milestones, maintain a decision log, and let automated checks continuously feed back to the coding agent.

## Evidence and limitations

The evidence comes from a single author experiment with no control group or cross-project success rates. Runtime, code volume, and passing stage checks do not equal production quality or general reliability.

[Source](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex)
