---
article_id: 16cf1751e404a6fbc8ad
source_content_hash: 5c67292a1e06cbc1e1dfb8e284abf11adef8f49248532998903d272b8f25d52a
source_summary_hash: 6794ef750586f4030ccdf33cd208ce93406835e1cae7d92dd4969d19dd782e40
generated_at: '2026-12-11T03:21:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The base language models consistently demonstrate superior performance
  across a multitude of downstream tasks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:37+00:00'
  input_hash: 5a2ff6ad003217bf5c42fa5c8770a579ae383d9af551d2201044d3b5411dc53e
---

# Qwen Technical Report

This report describes Alibaba's initial Qwen series of large language models, including base pretrained models at 1.8B, 7B, and 14B scale, plus the aligned Qwen-Chat models. Pretraining used up to 3 trillion tokens of multilingual Chinese/English text and code with a LLaMA-modified Transformer (RoPE, RMSNorm, SwiGLU, untied embeddings) and a ~152K vocabulary; NTK-aware interpolation, LogN-Scaling, and layered window attention extend context length at inference for free, cutting Qwen-14B perplexity to 3.42 on 16,384-token sequences. Qwen-14B base outperformed the best prior open 13B-class models on 7 benchmarks (MMLU 66.3, C-Eval 72.1, GSM8K 61.3, HumanEval 32.3, BBH 53.4), surpassing LLaMA2-70B on some tasks but trailing GPT-3.5 and GPT-4. For alignment, the team used ChatML-format SFT, built preference data with a ~6600-label taxonomy to train a reward model, and applied PPO; in human evaluation on 300 Chinese instructions, the RLHF model clearly beat the SFT model but fell slightly short of GPT-4. Qwen-Chat-14B showed strong tool use (98% tool selection accuracy, 2.4% wrong-call rate on an internal ReAct benchmark; 81.7% executable code rate on an internal Code Interpreter benchmark; 87.0% Run Mode code correctness on the Hugging Face Agent benchmark, near GPT-3.5). Specialized models include Code-Qwen (7B/14B, further pretrained on ~90B code tokens with multi-stage SFT; Code-Qwen-14B-Chat reaches HumanEval pass@1 of 66.4 and a 51.9 six-language average on HumanEvalPack) and Math-Qwen-Chat (7B/14B, math SFT; Math-Qwen-14B-Chat reaches GSM8K 69.8 and MATH 24.2, beating same-size open models and approaching Minerva-62B and GPT-3.5).

## Practical use

A detailed reference for the first-generation Qwen series' architecture choices, data preprocessing and deduplication, SFT/RLHF details (PPO hyperparameters, KL coefficient 0.04, reward normalization), context-length extension techniques, and benchmark scores of the era; also useful for comparing against contemporaneous open models (LLaMA2, Baichuan2, InternLM), with appendices covering ChatML data format examples, detailed benchmark tables, and human evaluation case studies.

## Evidence and limitations

The report covers only the 7B/14B base and chat models released and open-sourced at the time; later versions are out of scope. Benchmark scores are mostly official or OpenCompass best results, automatic and 300-instruction human evaluations are limited in scale; the tool-use and Code Interpreter benchmarks are internally built (excluding plugins seen in training), GPT-3.5/GPT-4 results came via OpenAI API (0613 versions), and the report itself acknowledges that pass@1/accuracy metrics cannot fully measure the gap to GPT-4.

[Source](https://qianwen-res.oss-cn-beijing.aliyuncs.com/QWEN_TECHNICAL_REPORT.pdf)
