---
article_id: a7700370014aade4c01c
source_content_hash: 7ff1d6313e41f1a2a3b5ef8488edec87bda51863bc636ca0e800a967ee5b83b2
generated_at: '2026-12-18T01:54:59+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7ff1d6313e41f1a2a3b5
source_anchor: ask how long it will stay relevant. A living artifact, one a team depends
  on
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:54:59+00:00'
  source_content_hash: 7ff1d6313e41f1a2a3b5ef8488edec87bda51863bc636ca0e800a967ee5b83b2
  reading_scope: full_text
---

# Claude Code 团队如何使用 Artifacts：临时与常驻两类工作产物

博客介绍 Claude Code 团队将 Artifacts 分为两类：临时产物服务于会议简报、评审简介、原型（midputs）等短期用途，用后即弃；常驻产物如项目追踪器、常设仪表板和评审队列，通过 connectors 拉取实时数据或 scheduled tasks 定期更新来保持最新。判断标准是先问该 artifact 能保持多久相关。文中还建议在丢弃临时产物前保存其 prompt 或版式以便复用。

**阅读价值：**提供区分和维护两类 Artifacts 的具体方法：用 connectors 让产物每次访问时拉取实时数据（默认使用查看者自己的 connectors）、用 scheduled tasks 定期更新、存储上限默认 100MB、需在云端运行定时任务以免依赖本地电脑，并附可直接使用的创建 prompt 模板。

**证据与限制：**文中截图仅为示意，不含真实数据；多数功能仅适用于付费计划的 Claude Code 与网页和桌面版 Claude 应用；scheduled tasks（原 routines）当时处于 research preview；Cloud 官方在 Claude Tag 中维护追踪器的做法属于团队自述工作流。

[原文](https://claude.com/resources/articles/how-the-claude-code-team-uses-artifacts)
