# Measuring political bias in Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-13

Anthropic describes its training and evaluation approach to political even-handedness in Claude, shaping behavior via system prompts and reinforcement-learning-based character training, and automating its earlier Paired Prompts human evaluation. The automated benchmark uses 1,350 prompt pairs spanning 150 topics and 9 task types to test six models, with Claude Sonnet 4.5 as the automated grader. Claude Opus 4.1 (95%) and Sonnet 4.5 (94%) scored close to Gemini 2.5 Pro (97%) and Grok 4 (96%), above GPT-5 (89%) and Llama 4 (66%); the evaluation is open-sourced.

## Practical use

Shows the concrete methodology for evaluating political bias in LLMs (Paired Prompts' three criteria: even-handedness, presentation of opposing views, refusal rates), cross-model comparison data, and real examples of character training. The evaluation code and dataset are open-sourced for reproduction or improvement.

## Evidence and limitations

Findings are based on Anthropic's own methodology and self-reported results, cover mainly current US political discourse, and test only single-turn interactions. Differences in model configurations and system prompts may affect comparability, other grader models could yield different scores, and since political bias has no agreed definition, alternative measurement approaches may produce different results.

[Source](https://www.anthropic.com/research/political-even-handedness)
