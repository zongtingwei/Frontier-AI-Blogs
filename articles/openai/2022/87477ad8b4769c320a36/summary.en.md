---
article_id: 87477ad8b4769c320a36
source_content_hash: d732d65377531057d63602b18046502ac5697d264721ca1ba04349d34aad52b2
source_summary_hash: 31472f72f2d23084d1c385906c8a76722d38a38bb1338303f7156383dbaf39d6
generated_at: '2026-12-11T03:02:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our labelers prefer outputs from our 1.3B InstructGPT model over outputs
  from a 175B GPT‑3 model
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:03:28+00:00'
  input_hash: 86f0cd120a6c9266e98f24f633a74bed386848c2b23ebcdf1dfa2e69fa7fdc95
---

# InstructGPT: aligning language models to follow instructions with RLHF

OpenAI trained InstructGPT using RLHF: collecting human demonstrations and output rankings, training a reward model, then fine-tuning GPT-3 with PPO. The 1.3B-parameter InstructGPT produced outputs preferred over those of 175B GPT-3 by labelers, while reducing fabricated facts and toxic outputs, and it became the default API model. The authors mixed some pretraining data into fine-tuning to reduce the 'alignment tax.'

## Practical use

Useful for understanding the concrete three-step RLHF pipeline (demonstrations, reward model, PPO fine-tuning) and practical methods for evaluating alignment via human preference and mitigating the alignment tax.

## Evidence and limitations

Evaluations rely mainly on OpenAI's own labelers' preferences plus public benchmarks like TruthfulQA and RealToxicityPrompts; the blog admits the model still generates toxic, biased, or fabricated content, alignment reflects labeler and team preferences rather than broader populations, and non-English settings were untested.

[Source](https://openai.com/index/instruction-following)
