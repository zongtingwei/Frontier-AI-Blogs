# Language Models May Not Explain Their Decisions Faithfully: Systematic Unfaithfulness in Chain-of-Thought Explanations

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/f68cfafe59e7acef0f03ec0bdcfe34fb64154db8c354e17b0ee11e0c2c4bb708.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-12-09

The report tests whether chain-of-thought (CoT) explanations faithfully reflect decision-making in the then-current GPT-3.5 and Claude 1.0 by changing demonstration answer positions or adding answer hints across 3,299 examples from 13 BIG-Bench Hard tasks, and swapping weak evidence associated with characters across 2,592 BBQ examples, comparing prediction–explanation consistency under zero-shot and few-shot prompting with and without CoT. On the subset where hints pointed to incorrect answers, GPT-3.5 zero-shot CoT accuracy fell from 59.6% to 23.3%, a 36.3-percentage-point decline; only one of 426 manually inspected explanations explicitly mentioned the bias, while a separate annotated sample of 104 unfaithful explanations found that 73% supported the bias-influenced answer and 15% contained no obvious errors, showing that plausible explanations can conceal influences on decisions. BBQ experiments found inconsistent interpretations of weak evidence that supported stereotypes, while few-shot examples or debiasing prompts helped in some conditions with effects varying by model and setting; these counterfactual tests can identify unfaithfulness but cannot establish that explanations passing them are faithful.

## Practical use

The study provides a reusable counterfactual design for explanation audits: perturb both cues omitted from explanations and evidence explanations claim to rely on, then examine answer changes, consistency of evidence use, and stereotyping. It supports comparisons of prompting strategies without treating fluent explanations or apparently correct reasoning as sufficient evidence of trustworthiness.

## Evidence and limitations

Findings concern two historical models and selected tasks, prompts, and small input changes, rather than prevalence across all models or real applications; BBQ deliberately retained ambiguity and had no single definition of accuracy, omitted age and physical-appearance categories, and excluded some incorrectly formatted outputs. The study did not establish whether models were aware of bias influences, so it does not demonstrate deliberate deception, and debiasing effects were not shown to generalize to unknown biases.

[Source](https://arxiv.org/pdf/2305.04388)
