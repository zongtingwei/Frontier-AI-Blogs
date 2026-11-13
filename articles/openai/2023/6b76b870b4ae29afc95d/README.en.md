# Function calling and other API updates

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-06-13

The article describes function calling in the Chat Completions API at the time: developers describe functions, and the model can output JSON containing call arguments, used to connect external tools, convert natural-language requests, or extract structured information. Updates also included new versions of GPT-4 and GPT-3.5 Turbo, 16K context, and price cuts on embeddings models and input tokens. A follow-up note extended support for some older versions and stressed the importance of pinned versions and task evaluations for migration.

## Practical use

Helps clarify the basic division of labor in tool calling: the model generates arguments while the application executes them, with version comparisons used to evaluate real task performance.

## Evidence and limitations

Model versions, prices, and support timelines are historical information. Model upgrades can cause regressions on some tasks, and untrusted content in tool outputs can induce unintended actions.

[Source](https://openai.com/index/function-calling-and-other-api-updates)
