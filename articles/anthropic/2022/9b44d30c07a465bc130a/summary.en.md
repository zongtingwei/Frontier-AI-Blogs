---
article_id: 9b44d30c07a465bc130a
source_content_hash: 2ba3a2f0ee4822c3b4ee0aa406bc6fc20b0a4be661423993cc8ef2e510d9e7c1
source_summary_hash: 1287710ef5a001a0d57ae43ceeb784c949787fe426bfe9b6861d4b5921398013
generated_at: '2026-11-13T15:45:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We apply preference modeling and reinforcement learning from human
  feedback (RLHF)
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: cd1fb5c2ba22ae5d309e6ab1d7802d2df6953d07fe0221e1fe35011cdd3fdcc9
---

# Training a Helpful and Harmless Assistant with RLHF: Methods, Evaluation, and Limitations

The report studies language models ranging from 13 million to 52 billion parameters, collecting helpful-dialogue and harmlessness red-team comparisons to train preference models whose scores reward PPO with a KL penalty; the base data contain 44,000 helpfulness and 42,000 red-team comparisons, supplemented by rejection-sampling data and online feedback from approximately five weeks of weekly model updates. Evaluations cover human-preference Elo, language tasks including MMLU, TruthfulQA, and HumanEval: larger models improved on most zero-shot tasks except TriviaQA, smaller models often lost capability, code-model gains were limited, mixing summarization and alignment data did not reduce preference-judgment accuracy, and controls with equal data volumes and hyperparameters supported preference gains from mixing in online data. Two independently trained sets of preference models revealed that larger preference models were more robust to reward overfitting but still disagreed at high rewards, with reward gains approximately linear in the square root of the policy's KL divergence from the initial model; excessive harmlessness optimization could cause over-refusal, and improved truthfulness or more positive sentiment toward demographic groups did not establish that errors or bias had been eliminated.

## Practical use

The report offers methods for RLHF data collection, preference modeling, online iteration, and independent reward evaluation. It is particularly useful for comparing model scale, data mixtures, and over-refusal, while distinguishing rising preference-model scores from improvements in actual human evaluations.

## Evidence and limitations

Findings are limited to the studied models, data, and evaluations and mainly describe average behavior rather than worst-case safety; feedback came largely from US crowdworkers, whose label agreement with researchers was about 63% and who could miss subtle factual errors, while independent preference models could share failure modes. Online training retrained models each round and added no new red-team comparisons, summarization compatibility was tested mainly at the preference-model level, and code gains were limited, with a base model supplied with examples sometimes performing better.

[Source](https://arxiv.org/pdf/2204.05862)
