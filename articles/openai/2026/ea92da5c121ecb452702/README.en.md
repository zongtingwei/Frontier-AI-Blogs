# How we built ChatGPT's novel ad stack for user trust and relevance

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-21

The article describes an ad architecture centered on stateful sessions and post-trained large models, in which continuously updated context tracks user intent and the model calls retrieval, filtering, scoring, and bidding tools. Ad serving and answer generation use separate models and code, allow serving no ad at all, and never delay answers waiting for ads, while final selection and pricing are done by the bidding tool. OpenAI also describes an improvement mechanism combining logs, model evaluations, and user feedback, and reports reaching a $1 billion annualized revenue run rate within 200 days of launch.

## Practical use

Gives a concrete architecture reference for conversational ad systems, especially for studying intent shifting across multi-turn conversations, isolation of ads from answers, and staged monitoring from candidate retrieval to actual impression.

## Evidence and limitations

The architecture's effectiveness and the revenue figure are company self-reports, without independent audits or controlled relevance experiments. An annualized run rate is not realized full-year revenue, and design-level isolation alone cannot prove user trust is protected.

[Source](https://openai.com/index/building-chatgpt-ad-stack)
