# Seed-Coder Open-Sourced: LLM-Based Code Data Building Method Validated

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-19

ByteDance's Seed team presents a model-centric code data pipeline that uses LLMs to score and filter code on readability, modularity, clarity, and reusability, plus a fine-tuned 1.3B Llama 2 structural model as an efficient quality scorer, producing a 6 trillion token code pretraining corpus with less reliance on manual rules. They trained and open-sourced the 8B Seed-Coder family (base, instruct, reasoning versions, MIT license), officially reporting near-state-of-the-art results among similar open models on code generation and completion, with 19.2% on SWE-bench Verified and Codeforces ELO 1,553.

## Practical use

Useful for learning LLM-based automatic filtering and scoring of code pretraining data and the post-training recipe (SFT, preference optimization, LongCoT reinforcement learning); model weights, data construction process, and technical report are public, suitable for reproducing or adapting the training route of small-scale code models.

## Evidence and limitations

Evaluation results are officially self-reported and should be checked against the technical report. The blog notes Seed-Coder was trained only on 6 trillion tokens of code data, so general natural language understanding and broad-task capability are weaker than general models like Qwen3 pretrained on 36 trillion tokens; SWE-bench and competition results reflect the evaluation at that time and not the model's later state.

[Source](https://seed.bytedance.com/en/blog/seed-coder-open-sourced-llm-based-code-data-building-method-validated)
