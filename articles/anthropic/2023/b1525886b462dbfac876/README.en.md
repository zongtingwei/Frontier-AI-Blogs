# Introducing 100K context windows

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-05-11

Claude expanded its context window from 9K to 100K tokens—roughly 75,000 words—for long-document analysis, cross-section Q&A, and longer conversations. In an official demo, after changing one line in a roughly 72K-token Great Gatsby, Claude-Instant identified the change in 22 seconds. The article lists applications such as summarizing podcast transcripts, retrieving developer documentation, and code analysis, and says the feature was available via API at the time.

## Practical use

Provides design references for long-text applications: multiple documents can be placed in one context for cross-document synthesis, information localization, and summarization tasks.

## Evidence and limitations

A single find-the-change demo does not reflect general accuracy on complex long-text reasoning; claims of superiority over vector retrieval lack systematic comparison, and the podcast case handled transcript text.

[Source](https://www.anthropic.com/news/100k-context-windows)
