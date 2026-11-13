# Prompt engineering for Claude's long context window

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-09-23

Anthropic tested long-context multiple-choice questions built from randomly concatenated government documents, comparing answering after first extracting relevant quotes against adding QA examples drawn from other passages within the document. The evaluation focused mainly on Claude Instant 1.2, with Claude 2 as a comparison. Per official reports, quote extraction and context-relevant examples generally improved recall, general-knowledge examples helped little, but answers positioned at the end could perform worse; across the compared strategies, Claude 2's accuracy rose from 0.939 to 0.961, roughly a 36% reduction in errors.

## Practical use

Provides a reproducible prompting reference for long-document QA: locate evidence first, use examples from the same context, and check how answer position and prompt layout affect performance.

## Evidence and limitations

Questions were model-generated and items answered incorrectly on short contexts were removed, and a 34% accuracy rate when no relevant material was present indicates guessing cues. The experiments are synthetic multiple-choice tasks with inconsistent statements about context length in the text, so results do not directly generalize to all long-document tasks.

[Source](https://www.anthropic.com/news/prompting-long-context)
