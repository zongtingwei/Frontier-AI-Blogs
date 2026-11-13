---
article_id: df8f12302a5b421ac186
source_content_hash: 15f88ac97490f1fc5f5dc643e5e8b26d14fa4faf0036165181de54e2f8da2533
generated_at: '2026-11-13T06:38:20+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: db5c4776ad506a
source_anchor: automated systems can identify potential misuse and return limited
  safety signals
validation: schema, Chinese text, exact source anchor, source version
---

# 为前沿模型提供零数据留存

文章介绍 Private Safety Processing，旨在支持零数据留存（ZDR）的同时，跨相关交互识别潜在滥用模式，而不让 OpenAI 人员访问底层内容。ZDR 部署的内容留在客户控制的基础设施，另有由客户掌握密钥的 OpenAI 加密存储方案；系统仅返回有限安全信号，文首 2026 年 9 月更新说明当时已向 API 客户分阶段推出。

**阅读价值：**帮助企业理解跨交互安全监测中的内容存放、密钥控制、人员访问与告警处理边界，为评估隐私需求和部署方案提供参考。

**证据与限制：**适用于符合条件的 API 客户，不能泛化为所有产品。ZDR 不代表客户侧不存内容或不进行自动分析；文章未提供完整技术实现或独立审计证据，分阶段推出也不代表全面开放。

[原文](https://openai.com/index/offering-zero-data-retention-for-frontier-models)
