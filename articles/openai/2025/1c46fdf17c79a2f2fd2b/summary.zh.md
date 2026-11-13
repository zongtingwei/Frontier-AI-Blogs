---
article_id: 1c46fdf17c79a2f2fd2b
source_content_hash: 7b6d5af52de6d34764a21e2da415c3f905184b0afbbd52d4efa8b650a120e704
generated_at: '2026-11-13T07:25:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0d7fae93dfdeea
source_anchor: these text-only models are compatible with our Responses API and are
  designed
validation: schema, Chinese text, exact source anchor, source version
---

# gpt-oss-120b 与 gpt-oss-20b 模型卡概述

页面介绍两款以 Apache 2.0 许可证及使用政策发布的开放权重纯文本推理模型，支持可调推理强度、工具使用、结构化输出和完整思维链。官方报告 gpt-oss-120b 默认模型在三类受跟踪能力中未达 High 指示阈值，针对生物化学和网络领域的对抗微调测试也未达对应等级。文中强调开放后无法撤销访问或追加统一防护，部署方需承担系统层面的安全设计。

**阅读价值：**有助于区分模型默认安全行为与部署系统的防护责任，并理解开放权重风险评估为何需要纳入恶意微调情景。

**证据与限制：**输入是模型卡概述，未包含完整实验细节；所述主要安全测试针对120b，特定微调实验未达到阈值不能证明所有攻击方式或下游系统均安全。

[原文](https://openai.com/index/gpt-oss-model-card)
