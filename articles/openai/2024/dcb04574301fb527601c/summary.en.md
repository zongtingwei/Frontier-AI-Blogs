---
article_id: dcb04574301fb527601c
source_content_hash: 2c2d8f3af434130013eb0e6c906bfaf3132e5e0382b145c49642acafb6250f61
source_summary_hash: ab7e6a7e5fc7c9db37b22ab5a425c363ef88e8ba7514a72bdc0e198c26ef5ec2
generated_at: '2026-12-23T01:40:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Rule-Based Rewards (RBRs) that aligns models to behave safely without
  extensive human data collection
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:46+00:00'
  input_hash: f99c1bc0adeabe03a1879fbb55b24d1d05191a460405e8d75e0d6d2c706e5572
---

# Improving Model Safety Behavior with Rule-Based Rewards

OpenAI introduces Rule-Based Rewards (RBR): simple propositions about model responses (e.g., whether they contain apologies, judge the user, or comply with the request) are combined into scoring rubrics, a frozen language model scores responses against these rules, and a fitted linear model is combined with a helpfulness-only reward model as an additional PPO training signal. Experiments show RBR-trained models match the safety of human-feedback training, reduce overrefusal of safe requests, do not degrade common capability benchmarks, and greatly cut human data needs; when safety policies change, rules can be added or modified for quick updates. Since the GPT-4 release, OpenAI's safety system has included RBR, with three designed response behaviors: hard refusal, soft refusal, and normal compliance.

## Practical use

Useful for understanding how to replace repeated human annotation with rule-based rewards for safety training within an RLHF pipeline; the three-response-type design and proposition-to-rule mapping examples serve as reference templates for designing conversational safety policies and reward rules. It also notes RBR suits tasks with clear rules and can combine with human feedback to cover subjective dimensions.

## Evidence and limitations

The safety comparisons come from OpenAI's own experiments and evaluation framework (helpfulness-harmfulness tradeoff curves), i.e., company-reported results; RBR does not suit subjective tasks like writing quality and must be paired with human feedback. The blog notes shifting safety checks from humans to AI may reduce human oversight and that biased reward models could amplify bias, so rules must be carefully designed for fairness and accuracy; the author adds that more ablations, synthetic-data rule development, and human evaluations are still needed.

[Source](https://openai.com/index/improving-model-safety-behavior-with-rule-based-rewards)
