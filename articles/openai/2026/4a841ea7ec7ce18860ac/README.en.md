# Introducing GPT-5.3-Codex-Spark

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-12

OpenAI released the GPT-5.3-Codex-Spark research preview, the first model designed for real-time coding, built in collaboration with Cerebras and running on the Cerebras Wafer Scale Engine 3 with output speeds above 1000 tokens per second. It targets instant interaction in Codex for targeted edits and logic tweaks with a lightweight working style that does not automatically run tests. At launch it is text-only with a 128k context window, available to ChatGPT Pro users with API access limited to a small set of design partners; OpenAI also reported reduced end-to-end latency across all models (80% lower per-turn overhead, 30% lower per-token overhead, 50% lower time to first token).

## Practical use

Developers can try real-time coding collaboration in the Codex app, CLI, and VS Code extension, and learn about the low-latency serving architecture and optimizations described in the post; benchmark numbers can inform model selection.

## Evidence and limitations

It is a research preview limited to ChatGPT Pro users, with API access only for a few design partners; usage is subject to separate rate limits and peak times may involve queuing or restricted access. SWE-Bench Pro and Terminal-Bench 2.0 scores are officially self-reported evaluations with estimated timings; the model outputs text only with a 128k context, and safety assessments concluded it does not reach the Preparedness Framework high-capability thresholds.

[Source](https://openai.com/index/introducing-gpt-5-3-codex-spark)
