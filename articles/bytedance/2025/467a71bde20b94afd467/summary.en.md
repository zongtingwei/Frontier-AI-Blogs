---
article_id: 467a71bde20b94afd467
source_content_hash: 26765ddea94ec9e03beae1b2f8a8b28303ab2ccecffc8af9ada1976e97bf15db
source_summary_hash: 39f3624457263a836c6432dca02eacc69d5a21bf2bfc689e3d20bd2a0802fd7a
generated_at: '2026-11-16T08:45:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Seed-Coder, a family of open-source code models of 8B size trained
  on the pipeline
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:51+00:00'
  input_hash: 4e7999117b8108174d52b81023e35287ed157e4e06a354a2ab03d17c20b189ac
---

# Seed-Coder Open-Sourced: LLM-Based Code Data Building Method Validated

ByteDance's Seed team presents a model-centric code data pipeline that uses LLMs to score and filter code on readability, modularity, clarity, and reusability, plus a fine-tuned 1.3B Llama 2 structural model as an efficient quality scorer, producing a 6 trillion token code pretraining corpus with less reliance on manual rules. They trained and open-sourced the 8B Seed-Coder family (base, instruct, reasoning versions, MIT license), officially reporting near-state-of-the-art results among similar open models on code generation and completion, with 19.2% on SWE-bench Verified and Codeforces ELO 1,553.

## Practical use

Useful for learning LLM-based automatic filtering and scoring of code pretraining data and the post-training recipe (SFT, preference optimization, LongCoT reinforcement learning); model weights, data construction process, and technical report are public, suitable for reproducing or adapting the training route of small-scale code models.

## Evidence and limitations

Evaluation results are officially self-reported and should be checked against the technical report. The blog notes Seed-Coder was trained only on 6 trillion tokens of code data, so general natural language understanding and broad-task capability are weaker than general models like Qwen3 pretrained on 36 trillion tokens; SWE-bench and competition results reflect the evaluation at that time and not the model's later state.

[Source](https://seed.bytedance.com/en/blog/seed-coder-open-sourced-llm-based-code-data-building-method-validated)
