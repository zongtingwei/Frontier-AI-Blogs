# Improving Model Safety Behavior with Rule-Based Rewards

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-07-24

OpenAI introduces Rule-Based Rewards (RBR): simple propositions about model responses (e.g., whether they contain apologies, judge the user, or comply with the request) are combined into scoring rubrics, a frozen language model scores responses against these rules, and a fitted linear model is combined with a helpfulness-only reward model as an additional PPO training signal. Experiments show RBR-trained models match the safety of human-feedback training, reduce overrefusal of safe requests, do not degrade common capability benchmarks, and greatly cut human data needs; when safety policies change, rules can be added or modified for quick updates. Since the GPT-4 release, OpenAI's safety system has included RBR, with three designed response behaviors: hard refusal, soft refusal, and normal compliance.

## Practical use

Useful for understanding how to replace repeated human annotation with rule-based rewards for safety training within an RLHF pipeline; the three-response-type design and proposition-to-rule mapping examples serve as reference templates for designing conversational safety policies and reward rules. It also notes RBR suits tasks with clear rules and can combine with human feedback to cover subjective dimensions.

## Evidence and limitations

The safety comparisons come from OpenAI's own experiments and evaluation framework (helpfulness-harmfulness tradeoff curves), i.e., company-reported results; RBR does not suit subjective tasks like writing quality and must be paired with human feedback. The blog notes shifting safety checks from humans to AI may reduce human oversight and that biased reward models could amplify bias, so rules must be carefully designed for fairness and accuracy; the author adds that more ablations, synthetic-data rule development, and human evaluations are still needed.

[Source](https://openai.com/index/improving-model-safety-behavior-with-rule-based-rewards)
