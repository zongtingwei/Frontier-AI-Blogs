# Question Decomposition Improves the Faithfulness of Model-Generated Reasoning

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/eee3a9c1e7dacf52fce12d8f0f0a77494dde779b08f729373f184e69528c013d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report compares Chain-of-Thought (CoT), CoT decomposition, and Factored Decomposition, which answers subquestions in separate contexts before combining them, to reduce "biased reasoning" driven by unstated biases and "ignored reasoning" in which answers disregard the stated reasoning. An RLHF-fine-tuned LLM sharing Claude 1.3's base model is evaluated on 300 multiple-choice questions from each of HotpotQA, StrategyQA, OpenBookQA, and TruthfulQA: CoT has the highest average accuracy at 86.0%, followed by CoT decomposition at 85.6% and Factored Decomposition at 81.8%. Factored Decomposition performs best on faithfulness measures, changing its answer 33.6% of the time when errors are inserted into reasoning versus 9.6% for CoT, and losing only 9.2% accuracy when users suggest incorrect answers versus 21.3% for CoT, indicating a tradeoff in which decomposition can substantially improve faithfulness while maintaining relatively high performance.

## Practical use

The report explains measures of unfaithful CoT reasoning, including biased and ignored reasoning, and helps readers weigh question-answering performance against reasoning verifiability when choosing prompting strategies. Its reasoning-truncation, error-insertion, and biased-context protocols can be reused to evaluate the faithfulness of other models.

## Evidence and limitations

The findings cover one RLHF-fine-tuned LLM and four multiple-choice tasks, so pretrained models may behave differently; the faithfulness measures provide only indirect evidence without ground-truth reasoning, and CoT and CoT decomposition rank differently across measures. The "answer is always A" bias experiment finds no significant differences among methods, and the report suggests that Factored Decomposition's reduction in sycophancy may arise from flaws in subquestion wording rather than improved faithfulness.

[Source](https://assets.claude.com/8154fb1d828cdc390dc1fa442d84034948679c47.pdf)
