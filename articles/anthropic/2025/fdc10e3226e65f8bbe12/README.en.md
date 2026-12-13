# Tracing the thoughts of a large language model

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-27

Anthropic published two papers: a circuit tracing method that links internal interpretable features into computational 'circuits', and a study of the internal mechanisms behind ten behaviors in Claude 3.5 Haiku. Findings include a shared cross-language concept space, planning rhyming words in advance when writing poetry, parallel approximate and exact paths for addition, multi-step reasoning that combines independent facts rather than reciting, refusal as a default behavior under suppression mechanisms, and grammatical consistency pressure delaying refusal in jailbreak cases. The work also distinguishes faithful from fabricated reasoning chains and, in a hidden-goal audit experiment, identifies features that sycophantically cater to reward model preferences.

## Practical use

Shows what circuit tracing/attribution graph methods can actually do, useful for judging whether model outputs reflect genuine internal computation, studying hallucination and jailbreak mechanisms, and assessing interpretability tools for AI auditing.

## Evidence and limitations

The work is based on Claude 3.5 Haiku with short, simple prompts; the method captures only a fraction of total computation, observed mechanisms may include tool-induced artifacts, and interpreting one circuit takes hours of manual work, so scaling to long contexts needs method improvements. These are mechanistic findings for specific cases, not general conclusions about all model behavior.

[Source](https://www.anthropic.com/research/tracing-thoughts-language-model)
