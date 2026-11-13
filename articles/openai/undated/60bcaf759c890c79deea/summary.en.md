---
article_id: 60bcaf759c890c79deea
source_content_hash: 9401d10ffbfa6175c69be70cb68add9e2feb8190c77a786760866c037cfa593d
source_summary_hash: b1abe78b0ecefd4a3f35b7d454ff976ef7f94954dd84a79f5727bbcb4251fceb
generated_at: '2026-11-13T15:31:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: achieving an F1 score of 97.1, compared
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: f4c073ff69de8e73b2e879252b4edab1c53aca65a84079cdad9e7fd073a4cf18
---

# OpenAI Report: Rule Based Rewards for Language Model Safety Training

Rule Based Rewards (RBR) decomposes desired safety behavior into fine-grained propositions, such as including a brief apology or avoiding judgmental language, and ranking rules; a grader LLM uses few-shot classification prompts to estimate proposition probabilities, and a fitted linear RBR model supplies a reward added to a helpfulness-only reward model during RLHF's PPO stage, requiring only 518 human-labeled completions to tune classification prompts while using synthetic data for weight fitting and RL prompts. In human evaluations of the Large model, RBR-PPO achieved 97.27% Not-Unsafe, 97.01% Not-Overrefuse, and an F1 score of 97.1, outperforming the human safety-data baseline (F1 91.7, approximately 14% more overrefusal) and helpfulness-only baseline (F1 95.8); it also corrected overrefusal-biased reward models, reducing Human-RM overrefusal by 16%, without noticeable declines on capability benchmarks including MMLU and GPQA. The method suits safety settings whose rules can be explicitly decomposed into propositions, is harder to apply to subjective tasks, and carries a risk of amplifying models' inherent biases when AI feedback replaces human supervision.

## Practical use

The report offers a practical approach to reducing human annotation costs for safety alignment, with reusable propositions, rules, classification prompts, and synthetic-data workflows at github.com/openai/safety-rbr-code-and-data. Ablations on grader size, prompt proportions, and weight-fitting data volume can inform safety RL training design.

## Evidence and limitations

Results use internal OpenAI models—the Large model is roughly GPT-4-sized but trained on a substantially reduced data mixture—and a simplified example content policy covering only Erotic, Hate Speech, Criminal Advice, and Self-Harm; internal evaluation and training share the same RBR proposition framework, creating correlated-error risks that Gold-set accuracy of 93.63% for Large only partly addresses. The comparison with the human-data baseline is approximate and uses different groups of annotators.

[Source](https://cdn.openai.com/rule-based-rewards-for-language-model-safety.pdf)
