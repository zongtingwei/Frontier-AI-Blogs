# Introducing GPT-4.1 in the API

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-14

The article introduces GPT-4.1, mini, and nano, released at the time via the API, all supporting up to one million tokens of context, with improvements focused on coding, instruction following, and long-context understanding. OpenAI reports GPT-4.1 scoring 54.6% on SWE-bench Verified and introduces OpenAI-MRCR for multi-round needle-in-a-haystack retrieval and Graphwalks for multi-hop reasoning. The article also lists cost and latency positioning across variants and partner companies' internal test cases.

## Practical use

Suitable for understanding this model generation's capability trade-offs and referencing its evaluation design for separately validating code editing, document retrieval, and multi-hop reasoning.

## Evidence and limitations

The SWE-bench score excludes 23 of 500 items; counting them as failures gives 52.1%. Results depend on prompting and tool configurations; enterprise cases are self-reported, the million-token context does not guarantee accurate complex reasoning, and pricing and availability were current at publication.

[Source](https://openai.com/index/gpt-4-1)
