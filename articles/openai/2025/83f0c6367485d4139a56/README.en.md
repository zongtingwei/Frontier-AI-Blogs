# Introducing GPT‑5.1 for developers

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-13

The article covers the then-released GPT‑5.1 API: the model adjusts thinking effort to task complexity and offers a no-reasoning mode, reducing latency and token use on simple requests while persistently exploring and checking on complex tasks. Companion features include prompt caching up to 24 hours and developer-integrated apply_patch and shell tools for iterative code edits and command execution. OpenAI reports an official SWE-bench Verified score of 76.3% and collects early enterprise feedback on speed, code quality, and tool calling.

## Practical use

Gives developers concrete integration ideas for choosing reasoning effort, designing multi-turn caching, and building code-edit and command-execution loops.

## Evidence and limitations

Benchmark scores depend on test configuration, and some evaluations do not outperform GPT‑5; enterprise efficiency figures come from each company's own assessment and cannot be generalized to all workloads. Tool calls still require the developer's system to actually execute and return results.

[Source](https://openai.com/index/gpt-5-1-for-developers)
