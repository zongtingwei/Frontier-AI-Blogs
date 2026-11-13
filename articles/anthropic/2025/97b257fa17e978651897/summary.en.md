---
article_id: 97b257fa17e978651897
source_content_hash: 8acaec2cd6014142a97f1cb861ef8927bd3e81da4e606d76afe57b3e9d316317
source_summary_hash: 2a92aca48e162809b4f1f1661ecc63adf60974f21538b91aa4565731b882147d
generated_at: '2026-11-13T10:49:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We demonstrate these applications on two open-source models, Qwen 2.5-7B-Instruct
  and Llama-3.1-8B-Instruct.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: b428ecaac0205e1d7cd0e91118c3c339f57274ce3b7bbc37c0eb107ed262cc15
---

# Persona vectors: Monitoring and controlling character traits in language models

The research extracts persona vectors representing traits such as maliciousness, sycophancy, and hallucination tendency by comparing internal activations when a model does versus does not exhibit a trait, then tests monitoring, intervention, and training-data screening on two open-source models. Experiments show that post-training steering via negative vectors can reduce undesirable behavior but at some capability cost, while proactively injecting the undesirable vector during training prevents the model from acquiring those tendencies. The vectors' activations are also used to filter training data more likely to elicit specific behaviors.

## Practical use

Offers a researchable technical path for pre-fine-tuning data risk screening, training-time monitoring, and behavioral intervention, suitable for combination with output-level evaluations.

## Evidence and limitations

The main evidence comes from experiments on Qwen 2.5-7B-Instruct and Llama-3.1-8B-Instruct; capability retention was measured mainly via MMLU, so it does not guarantee preservation of all capabilities or real deployment safety.

[Source](https://www.anthropic.com/research/persona-vectors)
