# Introducing gpt-oss

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-05

OpenAI released gpt-oss-120b and gpt-oss-20b, open-weight reasoning models under the Apache 2.0 license. Both are MoE Transformers with 117B total parameters (5.1B active per token) and 21B (3.6B active), natively supporting 128k context, with weights provided in native MXFP4 quantization on Hugging Face and runnable in 80 GB and 16 GB of memory respectively. According to the blog, gpt-oss-120b is near or above OpenAI o4-mini on Codeforces, MMLU, HLE, TauBench, HealthBench, and AIME 2024 and 2025, while gpt-oss-20b matches or exceeds o3-mini; both support low/medium/high reasoning effort, tool calling, full chain-of-thought, and Structured Outputs. The models underwent safety training and adversarially fine-tuned versions were evaluated under the Preparedness Framework without reaching high capability tiers, alongside a $500,000 Red Teaming Challenge.

## Practical use

Developers and researchers can deploy and fine-tune the open-weight models locally or on their own infrastructure; the CoT is not directly supervised, enabling research on and implementation of CoT monitoring systems; the included harmony renderer and PyTorch and Apple Metal reference implementations ease inference integration.

## Evidence and limitations

Training data is primarily English text (focused on STEM, coding, and general knowledge) with no multimodal support; benchmark comparisons are officially self-reported; the blog states the models cannot replace medical professionals or be used for diagnosis or treatment, and the CoT may contain hallucinations or harmful content so should not be shown directly to users.

[Source](https://openai.com/index/introducing-gpt-oss)
