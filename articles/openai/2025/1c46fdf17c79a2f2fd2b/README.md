# gpt-oss-120b 与 gpt-oss-20b 模型卡：开放权重推理模型及安全评估

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-05

该模型卡介绍 gpt-oss-120b 和 gpt-oss-20b 两款以 Apache 2.0 许可发布的开放权重纯文本推理模型，兼容 Responses API，支持工具调用（网页搜索、Python 代码执行）、完整思维链、Structured Outputs 以及可调节的推理力度。由于开源后攻击者可微调模型绕过安全限制，开发者需自行补充系统级防护。官方对 gpt-oss-120b 进行了 Preparedness Framework 可扩展能力评估，确认其默认版本未达到生物化学、网络攻击与 AI 自我改进三个追踪类别的高风险阈值；对抗性微调测试经安全咨询组（SAG）审核后也未发现达到高风险能力，且其微调后表现与已有开放模型接近。

### 用途

帮助开发者了解这两款开放模型的用途定位、自定义能力、安全风险特性与官方能力评估结论，以判断是否及如何在本地系统或智能体工作流中部署，并明确需要自行增加的安全防护责任。

### 证据与限制

能力评估结论为 OpenAI 自报结果，覆盖其 Preparedness Framework 三个追踪类别及两项补充问题；模型卡本身不代表任何具体部署系统的安全性，各使用方需自行决定并实施安全措施。

[原文](https://openai.com/index/gpt-oss-model-card)
