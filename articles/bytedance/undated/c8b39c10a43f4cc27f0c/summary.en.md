---
article_id: c8b39c10a43f4cc27f0c
source_content_hash: 498d4194bb0e7d601952a8b7d1e7ef7ea5711fe8f70e318bf52f448a8385c182
source_summary_hash: 8bba7479e7791272140535dee36e11ca3c9d782481b8ef093f6e0afcd304ccb8
generated_at: '2026-12-11T03:20:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our code pretraining data is produced by a model-centric data pipeline,
  which predominantly leverages
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:15+00:00'
  input_hash: dd277437e9e41c96546a6c00a2e06e6184e6c65350782e5adb6307631fbb3daf
---

# Seed-Coder: Let the Code Model Curate Data for Itself

ByteDance Seed's technical report introduces the open-source 8B Seed-Coder family (base, instruct, reasoning variants) built on a model-centric data pipeline instead of manual rules. A DeepSeek-V2-Chat oracle scores GitHub code on readability, modularity, clarity and reusability to train a 1.3B Llama-2-structured regression scorer that filters ~10% of files; the 6-trillion-token corpus includes file/repo-level code, 74M GitHub commits (~100B tokens), and ~1.2T tokens of code-related web data, with extended-context continued pretraining to 32K. The instruct model uses ~3M SFT samples plus DPO on 20K preference pairs; the reasoning model warms up on distilled LongCoT data then applies GRPO via the verl framework with progressive sequence scaling (16K→32K). Reported results: base HumanEval 77.4, MultiPL-E (8 languages) 67.6; instruct MHPP 36.2%, BigCodeBench 53.3%, FullStack Bench 55.8%, SWE-bench Verified (Agentless) 19.2%; reasoning LiveCodeBench (2410–2502) pass@1 53.6%, a 14.6-point gain from RL over the distilled model.

## Practical use

Shows how to filter code pretraining data at scale with LLM scorers (including full scoring prompts, oracle comparison, and ~0.91 MAE scorer evaluation), plus concrete engineering details on commits data, FIM (SPM mode), long-context packing, difficulty-aware SFT, sandbox self-correction, and GRPO curriculum filtering—useful as a reference for building code-model data pipelines.

## Evidence and limitations

Benchmark numbers are self-reported by the report authors, with comparisons depending on their chosen evaluation settings and time window; the report acknowledges the 6-trillion-token budget (lacking general web and math data) limits natural-language understanding versus models like Qwen3 trained on 36T tokens, and results are unverified in production. The reasoning model still lags top models on hard IOI and Codeforces problems.

[Source](https://raw.githubusercontent.com/ByteDance-Seed/Seed-Coder/master/Seed-Coder.pdf)
