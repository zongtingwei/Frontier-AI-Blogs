# Function calling and other API updates

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-06-13

OpenAI's blog announces function calling in the Chat Completions API, where developers describe functions with JSON Schema and gpt-4-0613 and gpt-3.5-turbo-0613 decide whether to call them and output JSON arguments matching the signature. It also introduces gpt-4-32k-0613 and gpt-3.5-turbo-16k (context of roughly 20 pages of text), cuts gpt-3.5-turbo input token pricing by 25% to $0.0015 per 1K input tokens and text-embedding-ada-002 by 75% to $0.0001 per 1K tokens. The older gpt-3.5-turbo-0301, gpt-4-0314, and gpt-4-32k-0314 models were originally set to shut down on September 13, 2023, later extended to at least June 13, 2024.

## Practical use

Developers can learn the three typical uses of function calling (chatbots with external tools, natural language to API/SQL calls, structured data extraction) and the functions and function_call parameters, and use the post to check pricing, context lengths, and deprecation timelines for planning API migration and costs.

## Evidence and limitations

This is an official announcement from June 2023 (with a July 20 update on the deprecation extension), so prices, model versions, and dates reflect that period only, not current availability. The model only outputs JSON while developers execute functions; the post warns that untrusted data in tool output can induce unintended model actions and recommends trusted tools plus user confirmation for operations with real-world effects.

[Source](https://openai.com/index/function-calling-and-other-api-updates)
