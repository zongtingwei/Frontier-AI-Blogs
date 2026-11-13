# Introducing GPT-5.3-Codex-Spark

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-12

The article introduces GPT-5.3-Codex-Spark, a smaller model for real-time coding launched at the time as a research preview for ChatGPT Pro users, with low-latency inference on Cerebras hardware. The company reported generation above 1,000 tokens per second; at launch it supported a 128k context window and text-only input, defaulting to small-scope edits and not running tests on its own. The article also describes connection and reasoning-path optimizations and claims the model completes software engineering benchmarks faster, positioning it for rapid interactive iteration.

## Practical use

Useful for understanding how real-time coding assistants trade off model size, inference hardware, and end-to-end latency, and for planning edit workflows that need fast feedback.

## Evidence and limitations

Speed and benchmark claims are vendor-reported, with task timing based on itemized estimates. The article gives no specific benchmark scores, and the research preview is subject to independent rate limits, capacity, and text-only input.

[Source](https://openai.com/index/introducing-gpt-5-3-codex-spark)
