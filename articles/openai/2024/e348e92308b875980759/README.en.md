# GPT-4 API general availability and deprecation of older models in the Completions API

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-04-24

OpenAI announced GPT-4 API access for all existing API developers with a history of successful payments, offering 8K context, with plans to open it to new developers by the end of the month. It also laid out a deprecation plan for older Completions API models: starting January 4, 2024, base models such as ada, babbage, curie, and davinci will automatically upgrade to babbage-002 or davinci-002; models like text-davinci-003 must be manually switched to gpt-3.5-turbo-instruct; old embeddings models must migrate to text-embedding-ada-002, and Edits API users must migrate to GPT-3.5 Turbo. The post notes the Chat Completions API already accounts for 97% of API GPT usage, and future product improvements will focus on that interface.

## Practical use

Helps API developers understand the GPT-4 access requirements at the time, the 8K context limit, and the mapping from old models to replacements with migration deadlines, useful for planning upgrades or model substitutions.

## Evidence and limitations

Content reflects the product status and plans at publication time; the official note that the ChatGPT API name was retired on April 24, 2024, and now refers to the GPT-3.5 Turbo API applies. Deprecation dates and replacement models are per the original announcement and do not represent current availability.

[Source](https://openai.com/index/gpt-4-api-general-availability)
