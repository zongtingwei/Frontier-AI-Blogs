# gpt-oss-120b and gpt-oss-20b: Technical Report on Open-Weight Models

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/8839e1efdf835be08ad1d60bfa99c8c4fdde15c7ef49eda6a8b910575fb699a0.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-08-05

Published by OpenAI in August 2025, this report introduces two Apache 2.0–licensed mixture-of-experts transformers: gpt-oss-120b with 116.8B total parameters, 5.1B active parameters and 36 layers, and gpt-oss-20b with 20.9B total parameters, 3.6B active parameters and 24 layers; MXFP4 quantization of MoE weights enables operation on a single 80GB GPU and a system with 16GB memory, respectively; both were pretrained on trillions of text tokens emphasizing STEM, code and general knowledge, using GPT-4o's CBRN pretraining filters and a June 2024 knowledge cutoff, with gpt-oss-120b requiring about 2.1 million H100 hours. Post-training uses o3-like chain-of-thought reinforcement learning and the harmony chat format, supporting low, medium and high reasoning effort, browsing, Python and custom function calls; OpenAI reports that gpt-oss-120b exceeds o3-mini and approaches o4-mini on AIME, GPQA, Codeforces and SWE-bench Verified, scoring 62.4% on the latter, and approaches o3 on HealthBench. Deliberative alignment trains refusal and instruction-hierarchy adherence, and neither default model reaches the Preparedness Framework's High threshold in biological and chemical capabilities, cybersecurity or AI self-improvement; after adversarial fine-tuning of gpt-oss-120b, SAG still assessed its capabilities as below High, while comparable biosafety evaluation results from Qwen 3 Thinking and Kimi K2 supported the report's conclusion that the release would not substantially advance the open-weight biological capability frontier; instruction-hierarchy performance and SimpleQA/PersonQA hallucination results were weaker than o4-mini, and chain-of-thought, although not subjected to optimization pressure, may contain hallucinations and should not be shown directly to end users.

## Practical use

Developers deploying or fine-tuning gpt-oss can use the architecture, parameter counts, quantization details, harmony format guidance, tool integration methods and full benchmark results. Safety teams can draw on the adversarial fine-tuning methodology and external expert review process to assess misuse risks and additional safeguards for open-weight models.

## Evidence and limitations

All performance figures are OpenAI-reported official evaluation results, and some benchmarks may represent capability lower bounds; health evaluations are not medical advice, and the models are not intended for diagnosis or treatment. Preparedness conclusions depend on specific threat-model assumptions involving technically skilled adversaries and substantial compute, and on a text-only architecture; weaker instruction-hierarchy and hallucination results than o4-mini mean developers must add production safeguards.

[Source](https://arxiv.org/pdf/2508.10925)
