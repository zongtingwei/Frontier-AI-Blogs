---
article_id: 265c6a0134aba9b6d5ff
source_content_hash: ea6dbc74ba8172d44fc96d7c8fa3395fc6cf190029c35ed570895dfd2daba998
source_summary_hash: 182097ae923d77a45d8d6c3c50cea07b67b62d43f77ba6362bfb092dd7a87c3f
generated_at: '2026-12-23T01:40:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: retained reasoning and compaction—tripled scores and cut output tokens
  by 6x on the public task set
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:44+00:00'
  input_hash: 3a2958d18002d8752e0f90425a8d21d9ace48f68373259b27aed17fc40bfa2df
---

# How Enabling Two Settings Tripled Our Scores on the ARC-AGI-3 Benchmark

OpenAI found that GPT-5.6 Sol scored only 7.8% on ARC-AGI-3 (GPT-5.5 just 0.4%), and traced the problem to the official evaluation framework discarding private reasoning after each action and using rolling truncation to drop older action records. Switching to the Responses API to retain reasoning and replace rolling truncation with compaction raised GPT-5.6 Sol from 13.3% to 38.3% on the public task set while cutting output tokens roughly 6x. The blog accordingly recommends API developers retain reasoning, enable compaction, and use the Responses API.

## Practical use

Helps developers understand that benchmark results can be affected by API settings and framework design, and gives concrete practice for retaining reasoning and enabling compaction in the Responses API to improve long-horizon agent performance; evaluators can use it to judge whether a benchmark matches real deployment configurations.

## Evidence and limitations

The data are OpenAI self-reported results for GPT-5.6 Sol on its public task set; scores use the RHAE metric, the model does not know the scoring method, and the blog estimates the average human tester scores 48%. The findings are observations under this benchmark and model/framework configuration; applicability to other tasks or models is unverified.

[Source](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores)
