---
article_id: 1c46fdf17c79a2f2fd2b
source_content_hash: ab757989dc754f78aa0875d0e0aee93558ca0ea0a68e38504c5b833b6f599bdc
generated_at: '2026-12-17T05:39:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ab757989dc754f78aa08
source_anchor: the default model does not reach our indicative thresholds for High
  capability
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:39:54+00:00'
  source_content_hash: ab757989dc754f78aa0875d0e0aee93558ca0ea0a68e38504c5b833b6f599bdc
  reading_scope: full_text
---

# gpt-oss-120b 与 gpt-oss-20b 模型卡：开放权重推理模型及安全评估

该模型卡介绍 gpt-oss-120b 和 gpt-oss-20b 两款以 Apache 2.0 许可发布的开放权重纯文本推理模型，兼容 Responses API，支持工具调用（网页搜索、Python 代码执行）、完整思维链、Structured Outputs 以及可调节的推理力度。由于开源后攻击者可微调模型绕过安全限制，开发者需自行补充系统级防护。官方对 gpt-oss-120b 进行了 Preparedness Framework 可扩展能力评估，确认其默认版本未达到生物化学、网络攻击与 AI 自我改进三个追踪类别的高风险阈值；对抗性微调测试经安全咨询组（SAG）审核后也未发现达到高风险能力，且其微调后表现与已有开放模型接近。

**阅读价值：**帮助开发者了解这两款开放模型的用途定位、自定义能力、安全风险特性与官方能力评估结论，以判断是否及如何在本地系统或智能体工作流中部署，并明确需要自行增加的安全防护责任。

**证据与限制：**能力评估结论为 OpenAI 自报结果，覆盖其 Preparedness Framework 三个追踪类别及两项补充问题；模型卡本身不代表任何具体部署系统的安全性，各使用方需自行决定并实施安全措施。

[原文](https://openai.com/index/gpt-oss-model-card)
