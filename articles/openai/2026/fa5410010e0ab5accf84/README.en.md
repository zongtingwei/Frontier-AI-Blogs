# Inside OpenAI's in-house data agent

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-29

The article describes OpenAI's internal data agent built on GPT-5.2, which finds tables, runs queries, and generates reports via natural language. The system combines metadata, historical queries, table-creation code semantics extracted with Codex, organizational documents, and editable memory, and queries live data on demand. Officially, quality is evaluated against human-written reference SQL and result sets; the agent inherits users' existing permissions and shows analytical assumptions, execution steps, and underlying results for verification.

## Practical use

Provides an architectural reference for enterprise data agents, particularly on code-semantics enrichment, layered retrieval, memory maintenance, result evaluation, and permission passthrough.

## Evidence and limitations

This is a custom internal tool, not an external product. Speed and quality gains come mainly from official accounts, and the article provides no systematic controlled evaluation data.

[Source](https://openai.com/index/inside-our-in-house-data-agent)
