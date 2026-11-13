# Studying Alignment with a General Language Assistant: Prompting, Preference Modeling, and Pretraining Transfer

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/8028204e5ddb7b028b07729257fb2588eaf9bb9cbcc27e77da19f0287103d069.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Using language models with approximately 13 million to 52 billion non-embedding parameters, the report operationalizes alignment as helpfulness, honesty, and harmlessness, comparing a prompt containing 14 example dialogues with context distillation that learns the prompt-conditioned distribution through KL divergence; evaluations using roughly 200 custom comparison questions, TruthfulQA, toxicity detection, code benchmarks, and about 6,000 human pairwise comparisons show improvements on several alignment measures and lower automated toxicity scores, with smaller capability losses for larger models and gains on some coding tasks, but possible regressions for smaller models. Ranked preference modeling substantially outperforms imitation learning on summarization, HellaSwag, and utilitarian judgments, while the methods perform similarly on binary tasks such as code correctness; preference-model pretraining on Stack Exchange, Reddit, and Wikipedia edits followed by limited target-preference fine-tuning improves sample efficiency, with binarized pretraining outperforming ranked pretraining by about 5 and 2 percentage points on average with 500 and 5,000 fine-tuning pairs, respectively. Combining preference and language-modeling losses during pretraining helps transfer, but these are early findings from specific models and evaluations, the report does not claim complete alignment, and human comparisons do not clearly distinguish the capabilities of the two largest models.

## Practical use

The report informs the choice of prompting or context-distillation baselines, comparisons of ranking and binary supervision, and transfer experiments for preference models with limited labeled data. Ablations of joint losses, end-of-sequence tokens, and evaluation formats can help investigate transfer gains and scoring differences.

## Evidence and limitations

The custom HHH evaluation does not adequately separate capability from alignment, honesty measures are not calibrated to each model's actual knowledge, automated toxicity detection contains labeling biases, and human preferences depend on evaluator training and task incentives. Some code-reranking results worsen as the candidate pool grows, indicating preference-model robustness weaknesses; anticipated reinforcement-learning benefits are not evidence of policy training completed in this report or guarantees of deployment safety.

[Source](https://arxiv.org/pdf/2112.00861)
