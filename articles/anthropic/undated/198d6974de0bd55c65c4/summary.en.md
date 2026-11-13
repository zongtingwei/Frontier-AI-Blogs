---
article_id: 198d6974de0bd55c65c4
source_content_hash: 8c43ae8f4a4bedbd9666967bdde233a316d26c948b9dc321e7b3748ecd6301ac
source_summary_hash: 0c425dfcf5a73e623b5cd7ab1fd1ef5b8693cb33d45de17b89a8263e5693dfca
generated_at: '2026-11-13T15:54:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Ranked preference modeling of complex hierarchies greatly improves
  on imitation learning.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 7f290e7732e8f867020bb6f5e0a2430ab295db34221e229fd09433cb8b43eb58
---

# Studying Alignment with a General Language Assistant: Prompting, Preference Modeling, and Pretraining Transfer

Using language models with approximately 13 million to 52 billion non-embedding parameters, the report operationalizes alignment as helpfulness, honesty, and harmlessness, comparing a prompt containing 14 example dialogues with context distillation that learns the prompt-conditioned distribution through KL divergence; evaluations using roughly 200 custom comparison questions, TruthfulQA, toxicity detection, code benchmarks, and about 6,000 human pairwise comparisons show improvements on several alignment measures and lower automated toxicity scores, with smaller capability losses for larger models and gains on some coding tasks, but possible regressions for smaller models. Ranked preference modeling substantially outperforms imitation learning on summarization, HellaSwag, and utilitarian judgments, while the methods perform similarly on binary tasks such as code correctness; preference-model pretraining on Stack Exchange, Reddit, and Wikipedia edits followed by limited target-preference fine-tuning improves sample efficiency, with binarized pretraining outperforming ranked pretraining by about 5 and 2 percentage points on average with 500 and 5,000 fine-tuning pairs, respectively. Combining preference and language-modeling losses during pretraining helps transfer, but these are early findings from specific models and evaluations, the report does not claim complete alignment, and human comparisons do not clearly distinguish the capabilities of the two largest models.

## Practical use

The report informs the choice of prompting or context-distillation baselines, comparisons of ranking and binary supervision, and transfer experiments for preference models with limited labeled data. Ablations of joint losses, end-of-sequence tokens, and evaluation formats can help investigate transfer gains and scoring differences.

## Evidence and limitations

The custom HHH evaluation does not adequately separate capability from alignment, honesty measures are not calibrated to each model's actual knowledge, automated toxicity detection contains labeling biases, and human preferences depend on evaluator training and task incentives. Some code-reranking results worsen as the candidate pool grows, indicating preference-model robustness weaknesses; anticipated reinforcement-learning benefits are not evidence of policy training completed in this report or guarantees of deployment safety.

[Source](https://arxiv.org/pdf/2112.00861)
