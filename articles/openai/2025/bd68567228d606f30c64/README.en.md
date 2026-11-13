# New tools for building agents: Responses API and Agents SDK

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-11

The article introduces the then-new Responses API, which integrates model calls with tools like web search, file search, and computer use, along with an open-source Agents SDK supporting handoffs, guardrails, and execution tracing. OpenAI reported SimpleQA scores for search models and multiple benchmark results for the computer-use model, while noting the latter remains unreliable on OS-level tasks. It also covers API migration plans, research-preview scope, and enterprise integration cases.

## Practical use

Provides a reference architecture for agent engineering, clarifying how models, tools, orchestration, tracing, and evaluation fit together and how to connect public web and internal documents.

## Evidence and limitations

Benchmark scores do not equal production reliability; the CUA's OSWorld success rate was only 38.1%, with human oversight recommended. Pricing, access tiers, and the Assistants API deprecation target were historical arrangements.

[Source](https://openai.com/index/new-tools-for-building-agents)
