---
article_id: 88a6af834d64f1d9c7db
source_content_hash: a2464284d8e90a4f328e63d20771510b59bacdcd5cae57093553b0cc3069effd
generated_at: '2026-12-13T12:39:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a2464284d8e90a4f328e
source_anchor: Claude ran 15 SQL queries synthesizing live data from six engineering
  systems
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:39:07+00:00'
  source_content_hash: a2464284d8e90a4f328e63d20771510b59bacdcd5cae57093553b0cc3069effd
  reading_scope: full_text
---

# Zapier 团队使用 Claude Cowork 委派实际工作的问答

博客以问答形式介绍 Zapier 三个团队使用 Claude Cowork 的实际工作流。产品营销负责人 Joe Stych 将首页构思流程接入自定义 skill 与 Zapier MCP，约 15 分钟生成可分享的 HTML 首页草稿；影响者营销经理 Matt Brown 用其端到端开发 GitHub Pages 上的实时影响者营销仪表盘；AI 自动化工程师 Larisa Cavallaro 让 Claude 运行 15 条 SQL 查询，综合 GitLab、Jira 等 6 个工程系统数据生成运营瓶颈交互式仪表盘。

**阅读价值：**展示了 Cowork 在本地文件访问、多系统集成、skills 与 MCP 架构下的具体用法，包括可复用 skill 设计、审查循环和会话沉淀经验的做法，可为团队规划 agentic 工作流提供参考。

**证据与限制：**内容为 Zapier 员工自述用例，效果来自官方客户访谈，依赖其内部数据栈（Databricks、Zapier MCP 等）和早期采用条件，未含第三方验证；具体成果仅代表当时个体团队实践。

[原文](https://claude.com/customers/zapier-cowork-qa)
