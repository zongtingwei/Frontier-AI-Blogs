# Introducing Citations on the Anthropic API

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-23

Citations splits user-provided PDFs or plain text into sentences (with custom chunking allowed) so Claude's answers can reference specific source passages, integrated into the Messages API. Anthropic's internal evaluation claims up to a 15% improvement in citation recall accuracy, and customer cases report fewer sourcing and formatting errors. Document processing is billed as input, while cited source text returned in answers incurs no output token charges.

## Practical use

Provides a source-attribution solution for document summarization, cross-document Q&A, and customer service systems, reducing work on hand-built citation prompting and format maintenance.

## Evidence and limitations

The internal evaluation lacks full methodology details, and customers' zero-error reports apply only to their applications and do not prove answers are generally hallucination-free. A citation pointing to source text does not guarantee the source is true or the inference valid; model support and pricing were current at the time of writing.

[Source](https://claude.com/resources/articles/introducing-citations-api)
