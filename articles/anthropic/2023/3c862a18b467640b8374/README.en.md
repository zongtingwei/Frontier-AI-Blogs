# Collective Constitutional AI: Aligning a Language Model with Public Input

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-10-17

Anthropic and the Collective Intelligence Project used the Polis platform to have about 1,000 US adults vote on and submit rules, collecting 1,127 statements and 38,252 votes, which were distilled into a public-sourced constitution. Two Claude Instant-scale models (Public and Standard) were trained with Constitutional AI. Evaluations showed comparable performance on MMLU and GSM8K and no significant Elo differences in helpfulness or harmlessness; the Public model scored lower on bias across all nine BBQ social dimensions, while its political leanings resembled the Standard model. The blog also details subjective decisions and lessons learned around participant screening, statement deduplication and rewriting, and prompt database selection.

## Practical use

Shows how democratic public input can be converted into AI training principles, including many previously undisclosed subjective judgments; directly useful for designing public-participation AI governance experiments and for Constitutional AI training practice (e.g., adjusting harmlessness data weighting).

## Evidence and limitations

The sample was only about 1,000 US adults screened for AI familiarity and is not globally representative; this was a preliminary experiment on small models with limited evaluation sets, and rewriting public statements into CAI principles involved subjective editing. The BBQ bias differences are small, and OpinionQA shows both models lean toward liberal respondents.

[Source](https://www.anthropic.com/research/collective-constitutional-ai-aligning-a-language-model-with-public-input)
