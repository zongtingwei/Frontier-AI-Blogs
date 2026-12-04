---
article_id: 887e2b9debca8e86bea0
source_content_hash: c7c286b36f057c6b24461bad6f0dd0cc6563f4baa6228fc6d142c2674fbc911a
generated_at: '2026-12-04T02:21:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c7c286b36f057c6b2446
source_anchor: Cut call-center handling time by about 30% and raised client satisfaction
  by roughly 35%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T02:21:00+00:00'
  source_content_hash: c7c286b36f057c6b24461bad6f0dd0cc6563f4baa6228fc6d142c2674fbc911a
  reading_scope: full_text
---

# Capitec 用 Claude 服务 2600 万银行客户的案例

南非 Capitec 银行在 AWS 重建系统后，先以读写分离、只读副本和自建成本检查代理作为防护栏，让 Claude 通过 Amazon Bedrock 访问 600 个 Amazon Aurora PostgreSQL 生产数据库，官方报告称至今未发生 AI 引发的事故。客户服务方面，基于 Claude Haiku 与 Sonnet 的 Capitec Pulse 在通话接通前预判来电原因，官方称呼叫中心处理时间缩短约 30%，客户满意度提升约 35%。工程方面，一名工程师用 Claude Code 在四个月内将网上银行重建至员工试用阶段，提交量增长约十倍，Claude 先筛查每次代码提交，约一半未达标者被退回。

**阅读价值：**了解大型银行如何在生产环境中部署 AI：资产保护优先的架构设计（读写分离、只读查询、成本代理）、代码审查流程、以及以原型替代需求文档的协作方式，可作为金融行业 AI 落地的具体参考。

**证据与限制：**数据为 Capitec 与 Anthropic 官方案例自报结果，效率与满意度提升未经独立验证；文中时间点（如 2026 年 11 月上线）为案例报告所述；具体实施细节依赖其 AWS 架构，不能直接推断适用于其他机构。

[原文](https://claude.com/customers/capitec)
