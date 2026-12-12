# Seed-Coder: Let the Code Model Curate Data for Itself

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/42dbb8935efd3023a3968871556adedac75379bdb7198aa3feb3863d1f006299.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

ByteDance Seed's technical report introduces the open-source 8B Seed-Coder family (base, instruct, reasoning variants) built on a model-centric data pipeline instead of manual rules. A DeepSeek-V2-Chat oracle scores GitHub code on readability, modularity, clarity and reusability to train a 1.3B Llama-2-structured regression scorer that filters ~10% of files; the 6-trillion-token corpus includes file/repo-level code, 74M GitHub commits (~100B tokens), and ~1.2T tokens of code-related web data, with extended-context continued pretraining to 32K. The instruct model uses ~3M SFT samples plus DPO on 20K preference pairs; the reasoning model warms up on distilled LongCoT data then applies GRPO via the verl framework with progressive sequence scaling (16K→32K). Reported results: base HumanEval 77.4, MultiPL-E (8 languages) 67.6; instruct MHPP 36.2%, BigCodeBench 53.3%, FullStack Bench 55.8%, SWE-bench Verified (Agentless) 19.2%; reasoning LiveCodeBench (2410–2502) pass@1 53.6%, a 14.6-point gain from RL over the distilled model.

## Practical use

Shows how to filter code pretraining data at scale with LLM scorers (including full scoring prompts, oracle comparison, and ~0.91 MAE scorer evaluation), plus concrete engineering details on commits data, FIM (SPM mode), long-context packing, difficulty-aware SFT, sandbox self-correction, and GRPO curriculum filtering—useful as a reference for building code-model data pipelines.

## Evidence and limitations

Benchmark numbers are self-reported by the report authors, with comparisons depending on their chosen evaluation settings and time window; the report acknowledges the 6-trillion-token budget (lacking general web and math data) limits natural-language understanding versus models like Qwen3 trained on 36T tokens, and results are unverified in production. The reasoning model still lags top models on hard IOI and Codeforces problems.

[Source](https://raw.githubusercontent.com/ByteDance-Seed/Seed-Coder/master/Seed-Coder.pdf)
