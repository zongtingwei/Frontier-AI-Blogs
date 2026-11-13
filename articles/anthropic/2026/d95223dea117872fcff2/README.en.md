# Would This Change Your Answer? Evaluating Explanations of LLM Behavior in the Wild with Counterfactual Experiments

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-21

The research proposes the CHIVE agent pipeline, which discovers anomalous behaviors in model conversations, measures behavior changes by modifying prompts and resampling, and produces counterfactual evaluation and training data. In experiments, prediction agents equipped with activation oracle, natural language autoencoder, or sparse autoencoder tools did not beat a baseline that read only the conversation transcript. The team also used this data to train Qwen3-8B and Qwen3.5-397B-A17B to predict the effects of prompt modifications, observing improvements on held-out prompt-hint tasks and other held-out scenarios.

## Practical use

Provides an actionable reference for testing model behavior explanations: evaluate explanations against measured post-intervention outcomes, set a transcript-only baseline, and distinguish newly added evidence from tools versus information already in the transcript.

## Evidence and limitations

Open-ended explanations are model-generated and not treated as ground truth; evaluations mostly involve simpler behaviors and differ from the complex internal-state investigations in system cards. The null result only constrains the tested tools and settings and does not prove all interpretability methods useless, and tool readings remain only suggestive evidence for causal claims.

[Source](https://alignment.anthropic.com/2026/chive)
