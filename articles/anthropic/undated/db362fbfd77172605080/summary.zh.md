---
article_id: db362fbfd77172605080
source_content_hash: cfaa1fa7d06cc9d35e766bd63ac2db17bad7ada76d51b68650e0054e300047dd
generated_at: '2026-12-13T12:38:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cfaa1fa7d06cc9d35e76
source_anchor: produced durable code at roughly 4–10x the rate of non-users
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:38:37+00:00'
  source_content_hash: cfaa1fa7d06cc9d35e766bd63ac2db17bad7ada76d51b68650e0054e300047dd
  reading_scope: full_text
---

# Deepgram 客户案例：用 Claude 实现代码与工程流程的代理化改造

博客介绍 Deepgram 将公司工程全面迁移到 Claude：先以对比测试选出 Claude Code，再于2026年中切换到 Claude Enterprise 并集中管理权限与 MCP 白名单。内部队列分析称常规与重度 Claude 用户的持久代码产出约为非用户的 4–10 倍，客户事故排查从数天缩短到分钟级；工程上通过 CLAUDE.md、SKILL.md 技能库和 MCP 连接 Slack、GitHub、Grafana 等工具，并由多代理系统 Deephive 支持客户支持。最高产团队约95%代码由 Claude 编写，研发团队替换约80%旧研究栈。

**阅读价值：**展示代理化工程改造的具体做法：以对比测试选型、用内部队列数据衡量代码持久性、把可复用解法沉淀为公司级技能、多代理支持系统的人审流程，可供规划团队级 AI 工具落地时参考。

**证据与限制：**数据为 Deepgram 自报或其内部分析结果，非独立第三方评测；“持久代码”为自定义指标（代码未被替换的比例），数字不可泛化到其他团队或公司。

[原文](https://claude.com/customers/deepgram)
