# GPT-4 Release: Multimodal Large Model and Evaluation Results

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-03-14

OpenAI released GPT-4, a multimodal large model that accepts image and text input and outputs text. The official report claims human-level performance on many professional and academic exam benchmarks, scoring around the top 10% on a simulated bar exam versus roughly the bottom 10% for GPT-3.5, and outperforming GPT-3.5's English MMLU score on translated versions in 24 of 26 languages. After six months of alignment iterations based on adversarial testing, the model scored 40% higher than GPT-3.5 on factuality evaluations and showed an 82% lower tendency to respond to disallowed content; text input was available via ChatGPT Plus and the API, image input was a research preview, and the OpenAI Evals evaluation framework was open-sourced.

## Practical use

Documents GPT-4's officially reported capability benchmarks, multilingual performance, and safety mitigations at launch, plus API pricing ($0.03 per 1K prompt tokens for 8K context); OpenAI Evals can be used to build custom evaluation benchmarks and track model performance across versions.

## Evidence and limitations

A small number of exam benchmark questions were seen during training; OpenAI says results remain representative but not fully clean, and factuality and safety improvements come from OpenAI's internal evaluations. The model still hallucinates, makes reasoning errors, and its calibration degraded after post-training, and the training predictability analysis was extrapolated from models with 10,000x less compute—an OpenAI self-reported method.

[Source](https://openai.com/index/gpt-4-research)
