---
article_id: 76e2cf7920263bcc55d7
source_content_hash: a1009ca2f85a6bb7e02facf9572b9f0adfa5201d98a4f3a38639d73908a26e15
generated_at: '2026-11-16T11:22:56+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: a1009ca2f85a6bb7e02f
source_anchor: This experimental feature continuously scans your code to propose improvements
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:55+00:00'
  source_content_hash: a1009ca2f85a6bb7e02facf9572b9f0adfa5201d98a4f3a38639d73908a26e15
  reading_scope: full_text
---

# Jules 新增主动任务建议、定时任务与部署修复

博客介绍 Jules 的主动维护更新：实验性 Suggested Tasks 当时向 Google AI Pro 和 Ultra 订阅者开放，最多扫描五个仓库，从 #todos 注释提出可审核、批准或忽略的改进建议。Scheduled Tasks 按设定周期执行维护；Render 集成则在 Jules PR 部署失败时分析日志、编写修复并提交供审核的 PR。官方以 Stitch 团队安排每日智能体处理性能、安全、无障碍和测试覆盖任务为案例。

**阅读价值：**为依赖检查、周期性仓库维护和部署失败排查提供自动化配置思路，并展示通过任务角色划分安排持续维护的方法。

**证据与限制：**Stitch 的贡献与效率描述属于内部案例，未给出量化对照或独立验证；建议任务当时仍属实验功能，发布时的订阅和仓库限制不能视为当前政策，修复 PR 仍需审核。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/jules-proactive-updates)
