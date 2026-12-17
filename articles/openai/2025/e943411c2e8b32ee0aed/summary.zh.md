---
article_id: e943411c2e8b32ee0aed
source_content_hash: f4efa30e3bfef29fcabfba17b40df8e4a1c21507c8d45ab2db5f142bcdbe0aa1
generated_at: '2026-12-17T05:39:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f4efa30e3bfef29fcabf
source_anchor: trained to reason from a provided policy in order to label content
  under that policy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:39:46+00:00'
  source_content_hash: f4efa30e3bfef29fcabfba17b40df8e4a1c21507c8d45ab2db5f142bcdbe0aa1
  reading_scope: full_text
---

# gpt-oss-safeguard 技术报告：基于策略的内容分类模型及基线安全评估

博客介绍 gpt-oss-safeguard-120b 和 gpt-oss-safeguard-20b 两个开放权重推理模型，从 gpt-oss 后训练而来，用于根据提供的策略对内容进行标注，采用 Apache 2.0 许可。模型为纯文本，兼容 Responses API，可自定义、提供完整思维链、支持低中高三档推理强度和 Structured Outputs。官方建议将其用于按策略分类内容而非直接面向终端用户，并报告了以底层 gpt-oss 模型为基线的聊天场景安全评估结果，以及初步的多语言聊天性能评估。

**阅读价值：**了解这两个模型的设计定位（按给定策略做内容分类）、许可方式、可用功能（完整思维链、可调推理强度、结构化输出）以及官方基线安全评估和多语言初步评测的范围与结论。

**证据与限制：**安全指标描述的是模型在聊天场景下的表现，官方明确表示模型并非面向此类用途；多语言评估是在聊天设置下进行，并不直接反映按策略分类时的性能。模型训练未加入额外的生物或网络安全数据，官方认为此前对 gpt-oss 最坏情况估计的工作可交叉适用；博客未给出具体评测数字。

[原文](https://openai.com/index/gpt-oss-safeguard-technical-report)
