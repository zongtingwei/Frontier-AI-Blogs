---
article_id: 329d2b046e0b85f79ce8
source_content_hash: 94dd600ac4e349807c4428813143f2d1eaa813982b6edc0ba3591f4417f9d9bb
generated_at: '2026-11-13T06:13:14+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ef8d1a344580e0
source_anchor: The team took 28.7 hours, used one-third as many output tokens
validation: schema, Chinese text, exact source anchor, source version
---

# 使用 Claude Fable 5.2 安全扩展多代理团队

官方报告，在一项探索性实验中，1,000个运行早期 Claude Fable 5.2 的代理借助 Git、共享数据库及 Lean 工具，在28.7小时内重现费马大定理形式化证明。团队自行组织任务分配与递归拆分，输出 token 约为此前工作的三分之一、证明长度约为七分之一；运行采用独立隔离环境、实时动作检查及离线监测。

**阅读价值：**为大规模代理协作提供共享状态管理、动态任务拆分、独立运行环境与分层监测的设计参考。

**证据与限制：**实验预先提供60个命题、证明路线提示及47个已证引理，并非从零发现证明；运行时仅使用动作监测，思维链监测后来才加入，单次受限实验不能证明通用协作能力或绝对安全。

[原文](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2)
