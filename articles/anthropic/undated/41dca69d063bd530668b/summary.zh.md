---
article_id: 41dca69d063bd530668b
source_content_hash: b1939ec85fff12cb6bd12089a9b1a2b0a16ce800b69558f708ebec2e90a9ead6
generated_at: '2026-12-13T12:39:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b1939ec85fff12cb6bd1
source_anchor: 'creates data pipelines through natural language: users describe what
  they need in plain English'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:39:32+00:00'
  source_content_hash: b1939ec85fff12cb6bd12089a9b1a2b0a16ce800b69558f708ebec2e90a9ead6
  reading_scope: full_text
---

# Matillion 基于 Claude 构建 AI 助手 Maia，将数据管道创建从40小时缩短至1小时

该案例博客介绍数据集成平台 Matillion 在测试18个月多个模型后选择 Claude，构建 AI 助手 Maia。用户用自然语言描述需求即可生成生产就绪的数据管道，Claude 无需额外训练即理解其专有 YAML 格式 Data Pipeline Language（DPL）。Maia 普遍可用后，客户可将原本约40小时的管道创建缩短至1小时；Matillion 内部80%开发者使用 Claude Code，自报 pull request 耗时平均减少41%。

**阅读价值：**了解企业如何评估和选型基础模型（考察专有语言理解、多步推理与工具调用）、用三个 LLM 组成运行-测试-评判的测试框架度量智能体性能，以及数据团队用自然语言管道生成与遗留 ETL 迁移减少积压的做法。

**证据与限制：**40小时至1小时及41%等数据来自企业自报与内部调查，博客未提供独立验证；标题中的提速针对 Matillion 客户场景，不代表一般结果；未来语义目录计划仅为展望。

[原文](https://claude.com/customers/matillion)
