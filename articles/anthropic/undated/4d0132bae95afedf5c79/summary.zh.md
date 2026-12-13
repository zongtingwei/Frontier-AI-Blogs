---
article_id: 4d0132bae95afedf5c79
source_content_hash: 4896ff230f0df341544101531f70cbd74ae42972996c5fdf546901abaab8636a
generated_at: '2026-12-13T12:39:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4896ff230f0df3415441
source_anchor: eSentire is a managed detection and response (MDR) provider that protects
  millions of endpoints
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:39:30+00:00'
  source_content_hash: 4896ff230f0df341544101531f70cbd74ae42972996c5fdf546901abaab8636a
  reading_scope: full_text
---

# eSentire 客户案例：用 Claude Opus 4.6 在生产环境规模化运行威胁调查

博客介绍 MDR 服务商 eSentire 的 Atlas 平台通过 Amazon Bedrock 和 Agent SDK 运行 Claude Opus 4.6，以多智能体架构自动执行威胁调查，平均每次调查发起 44 次工具调用，跨端点、身份、网络与云遥测关联信号。官方报告的 12 个月生产数据包括：12 万次以上自主调查、99.96% 勒索软件在文件加密前被遏制、与资深 SOC 专家裁定结果一致率超过 90%（基于 500 多例裁定样本）、每客户确认攻击检出增加 41%、告警总量下降 11%。资深分析师仍审查每个关键发现，承担遏制决策与修复策略。

**阅读价值：**了解企业如何在真实安全运营中部署智能体调查，包括多智能体工作流设计、专家对齐的持续生产评估方法，以及评估安全大模型时以真实开放场景替代饱和基准的思路。

**证据与限制：**数据为 eSentire 官方自报结果，来自该特定生产环境，非独立第三方验证；专家一致率基于抽样裁定样本；遏制率、检出提升等指标依赖其内部定义与度量方式，不代表所有部署环境都能复现。

[原文](https://claude.com/customers/esentire)
