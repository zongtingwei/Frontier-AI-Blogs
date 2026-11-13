# The components of agent memory

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-06

The article breaks down cross-session agent memory into logs, memory notes, knowledge representations, and injected context, and introduces an offline curation process called dreaming that revisits records, corrects errors, and maintains a knowledge wiki. Database Q&A and game evaluations showed memory gains depend on the model's ability to filter important information and verify rules, while fixed recording rules sometimes hurt performance. In an internal document evaluation, wiki plus search reached up to 61% rubric coverage versus 53% for search alone; cross-document integration tasks benefited more, while simple retrieval showed no clear improvement.

## Practical use

It gives architecture and evaluation guidance for long-running agents: keep traceable logs, separate verified rules from guesses, limit injected context size, organize knowledge by task needs, and avoid concurrent writes overwriting each other.

## Evidence and limitations

The evidence comes from specific benchmarks, internal documents, and game cases, and some model comparisons in the games were observed only once, so they cannot establish general causal effects of memory design. Offline curation costs extra compute and can introduce redundancy, omissions, or errors, and the best update frequency and maintenance costs remain unexplored.

[Source](https://www.anthropic.com/research/components-of-agent-memory)
