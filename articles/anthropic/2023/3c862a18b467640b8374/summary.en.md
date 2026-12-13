---
article_id: 3c862a18b467640b8374
source_content_hash: 509e68c92afce3d4fa9a682807c6f0a45a2f573eef375af8bdd44e1bfc342486
source_summary_hash: 184d113a9a4e07531c753acef9896d0c6b8fe01d589949f84bdfc0d4926281bf
generated_at: '2026-12-13T12:42:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: involving ~1,000 Americans to draft a constitution for an AI system
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:18+00:00'
  input_hash: 735f30829b6400b89f42fa5c492c7bf5b45c75809661388e2049817dceca1592
---

# Collective Constitutional AI: Aligning a Language Model with Public Input

Anthropic and the Collective Intelligence Project used the Polis platform to have about 1,000 US adults vote on and submit rules, collecting 1,127 statements and 38,252 votes, which were distilled into a public-sourced constitution. Two Claude Instant-scale models (Public and Standard) were trained with Constitutional AI. Evaluations showed comparable performance on MMLU and GSM8K and no significant Elo differences in helpfulness or harmlessness; the Public model scored lower on bias across all nine BBQ social dimensions, while its political leanings resembled the Standard model. The blog also details subjective decisions and lessons learned around participant screening, statement deduplication and rewriting, and prompt database selection.

## Practical use

Shows how democratic public input can be converted into AI training principles, including many previously undisclosed subjective judgments; directly useful for designing public-participation AI governance experiments and for Constitutional AI training practice (e.g., adjusting harmlessness data weighting).

## Evidence and limitations

The sample was only about 1,000 US adults screened for AI familiarity and is not globally representative; this was a preliminary experiment on small models with limited evaluation sets, and rewriting public statements into CAI principles involved subjective editing. The BBQ bias differences are small, and OpinionQA shows both models lean toward liberal respondents.

[Source](https://www.anthropic.com/research/collective-constitutional-ai-aligning-a-language-model-with-public-input)
