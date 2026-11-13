# Training a Helpful and Harmless Assistant with RLHF: Methods, Evaluation, and Limitations

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/26e390d4f76938d2e2591225603637c643cc108e94afb756c65f5d2e0fc9037b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-04-12

The report studies language models ranging from 13 million to 52 billion parameters, collecting helpful-dialogue and harmlessness red-team comparisons to train preference models whose scores reward PPO with a KL penalty; the base data contain 44,000 helpfulness and 42,000 red-team comparisons, supplemented by rejection-sampling data and online feedback from approximately five weeks of weekly model updates. Evaluations cover human-preference Elo, language tasks including MMLU, TruthfulQA, and HumanEval: larger models improved on most zero-shot tasks except TriviaQA, smaller models often lost capability, code-model gains were limited, mixing summarization and alignment data did not reduce preference-judgment accuracy, and controls with equal data volumes and hyperparameters supported preference gains from mixing in online data. Two independently trained sets of preference models revealed that larger preference models were more robust to reward overfitting but still disagreed at high rewards, with reward gains approximately linear in the square root of the policy's KL divergence from the initial model; excessive harmlessness optimization could cause over-refusal, and improved truthfulness or more positive sentiment toward demographic groups did not establish that errors or bias had been eliminated.

## Practical use

The report offers methods for RLHF data collection, preference modeling, online iteration, and independent reward evaluation. It is particularly useful for comparing model scale, data mixtures, and over-refusal, while distinguishing rising preference-model scores from improvements in actual human evaluations.

## Evidence and limitations

Findings are limited to the studied models, data, and evaluations and mainly describe average behavior rather than worst-case safety; feedback came largely from US crowdworkers, whose label agreement with researchers was about 63% and who could miss subtle factual errors, while independent preference models could share failure modes. Online training retrained models each round and added no new red-team comparisons, summarization compatibility was tested mainly at the preference-model level, and code gains were limited, with a base model supplied with examples sometimes performing better.

[Source](https://arxiv.org/pdf/2204.05862)
