---
article_id: 3ba5eb5d4b1f33284db3
source_content_hash: bc5bfd1103fccfccf94bc70b748ba8e966e3ea6567f5b09911305979fd4519c0
generated_at: '2026-12-04T12:17:08+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: bc5bfd1103fccfccf94b
source_anchor: It is built for high-volume, cost-sensitive work such as summaries
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:08+00:00'
  source_content_hash: bc5bfd1103fccfccf94bc70b748ba8e966e3ea6567f5b09911305979fd4519c0
  reading_scope: full_text
---

# Claude Haiku 5.5 的定价、能力与迁移注意事项

博客介绍，Claude Haiku 5.5（claude-haiku-5-5）面向摘要、分类、数据库查询和子代理等高量、成本敏感任务；提示词低于10万 token 时，输入和输出每百万 token 分别为0.10和0.50美元，高于10万时分别为0.50和2.50美元，官方称平均运行成本比 Haiku 4.5 低约75%。其上下文窗口为100万 token、最高输出12.8万 token，自适应思考支持 effort 参数，当时可在 Claude API、AWS、Bedrock、Google Cloud 和 Microsoft Foundry 使用。Haiku 4.5 代码可能因旧参数或工具报400错误，默认自适应思考可能先返回 thinking 块，同一文本也可能消耗更多 token。

**阅读价值：**可用于估算不同提示长度的成本，并在升级前检查思考方式、采样参数、助手预填、计算机工具及 token 用量变化。

**证据与限制：**成本优势是官方自报平均值，博客未给独立评测。手动扩展思考的 budget_tokens、temperature、top_p、top_k 和助手预填可能报400；computer_20250124 也报400，需按平台改用 computer_toolset_20260801（Claude API、Google Cloud）或 computer_20251124（Bedrock）。

[原文](https://claude.com/changelog/claude-haiku-5-5)
