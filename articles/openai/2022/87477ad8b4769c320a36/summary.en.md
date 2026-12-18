---
article_id: 87477ad8b4769c320a36
source_content_hash: 00de1fa303d849cfc4aeb827f7b99c3ca4ac16396d4eeac3feefca6bd77d5671
source_summary_hash: ebf829f5dd1ed3855859d9b45602817ed57c5c9d73ebc6507634a7f8085da20d
generated_at: '2026-12-18T01:59:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: trained language models that are much better at following user intentions
  than GPT‑3 while also making them more truthful
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:38+00:00'
  input_hash: 93bbc37a2a9200e9068fd4014fd912b015ef0ea2987b6747b28f2eeeeafa0b4b
---

# Aligning language models to follow instructions

OpenAI describes InstructGPT: using prompts submitted by API users, labelers first write demonstrations for supervised fine-tuning, then rank model outputs to train a reward model, and finally fine-tune GPT-3 with PPO using the reward model as the signal. Results show labelers prefer 1.3B InstructGPT outputs over 175B GPT-3, the model fabricates facts less and is slightly less toxic, and performance on academic NLP benchmarks was preserved by mixing in pretraining data. These models were deployed at the time as the default language models on the API.

## Practical use

Explains the concrete three-step RLHF process (demonstration collection, reward model training, PPO fine-tuning) and the method of mitigating the alignment tax (mixing original pretraining data into likelihood training), useful for studying human-feedback alignment.

## Evidence and limitations

The blog itself states the models still generate toxic, biased, and sexual violence content and fabricate facts; they were trained only on English instructions and skew toward English-speaking cultural values. The models may also be more easily misused to produce unsafe outputs, reliable instruction refusal remains an open problem, performance on broader user preferences and disagreement among human raters needs further study, and some toxicity metrics (e.g., rates of pornographic/violent content) showed no significant improvement over GPT-3.

[Source](https://openai.com/index/instruction-following)
