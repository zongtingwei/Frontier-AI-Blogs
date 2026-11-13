---
article_id: 34508b0b103bf74b414e
source_content_hash: 9cb3d21bb4de830921297bf5dbeb413f1e1e4392033fe298898314f43a94fcb4
source_summary_hash: 8bdd3ad1905e69a351cf98119e7d3730efbf04af55e0203f17beacd5a22d085d
generated_at: '2026-11-13T10:56:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Extracting reference quotes relevant to the question before answering
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:22+00:00'
  input_hash: 670e6a8ca3789bddc626e2ae9d6a7dbe2e6ab32c290c7e0dedfd092e2300685c
---

# Prompt engineering for Claude's long context window

Anthropic tested long-context multiple-choice questions built from randomly concatenated government documents, comparing answering after first extracting relevant quotes against adding QA examples drawn from other passages within the document. The evaluation focused mainly on Claude Instant 1.2, with Claude 2 as a comparison. Per official reports, quote extraction and context-relevant examples generally improved recall, general-knowledge examples helped little, but answers positioned at the end could perform worse; across the compared strategies, Claude 2's accuracy rose from 0.939 to 0.961, roughly a 36% reduction in errors.

## Practical use

Provides a reproducible prompting reference for long-document QA: locate evidence first, use examples from the same context, and check how answer position and prompt layout affect performance.

## Evidence and limitations

Questions were model-generated and items answered incorrectly on short contexts were removed, and a 34% accuracy rate when no relevant material was present indicates guessing cues. The experiments are synthetic multiple-choice tasks with inconsistent statements about context length in the text, so results do not directly generalize to all long-document tasks.

[Source](https://www.anthropic.com/news/prompting-long-context)
