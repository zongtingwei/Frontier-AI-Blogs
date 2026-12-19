# OpenAI 发布 gpt-oss-120b 与 gpt-oss-20b 开放权重推理模型

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-05

OpenAI 发布 gpt-oss-120b 和 gpt-oss-20b 两个开放权重推理模型，采用 Apache 2.0 许可。两模型均为 MoE 架构 Transformer，总参数分别为 117B（每 token 激活 5.1B）和 21B（激活 3.6B），原生支持 128k 上下文，权重在 Hugging Face 上以 MXFP4 原生量化提供，分别可在 80 GB 和 16 GB 内存中运行。博客介绍 gpt-oss-120b 在 Codeforces、MMLU、HLE、TauBench、HealthBench、AIME 2024 与 2025 等评测上接近或超过 OpenAI o4-mini，gpt-oss-20b 达到或超过 o3-mini 水平；两者支持低、中、高三档推理力度、工具调用、完整 CoT 和 Structured Outputs。安全方面经安全训练并在 Preparedness Framework 下用对抗性微调版本评估，恶意微调模型未能达到高能力等级，同时发起奖金 50 万美元的 Red Teaming Challenge。

### 用途

可供开发者和研究者在本地或自有基础设施上部署、微调开放权重模型；CoT 未做直接监督，可用于研究和实现 CoT 监控系统；附带的 harmony 渲染器和 PyTorch、Apple Metal 参考实现便于推理接入。

### 证据与限制

模型训练数据以英文文本为主（侧重 STEM、编程和通用知识），不支持多模态；基准对比结果为官方自报；博客明确说明这些模型不能替代医疗专业人员，不用于疾病诊断或治疗；CoT 中可能含幻觉或有害内容，不应直接向用户展示。

[原文](https://openai.com/index/introducing-gpt-oss)
