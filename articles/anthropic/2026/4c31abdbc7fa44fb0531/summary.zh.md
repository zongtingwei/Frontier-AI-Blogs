---
article_id: 4c31abdbc7fa44fb0531
source_content_hash: bee1075041a317b23cd4f20a325e6651e3a63e57329e524bc0cdaa033e0600af
generated_at: '2026-11-13T07:00:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d48d9d2b38b932
source_anchor: You can also configure routines to be triggered by API calls.
validation: schema, Chinese text, exact source anchor, source version
---

# Claude Code 推出 routines 云端自动化例程

文章介绍当时以研究预览推出的 routines：将提示词、代码仓库和连接器配置为可重复运行的云端自动化，通过时间表、API 请求或 GitHub 事件触发，无需保持本地电脑开启。GitHub 例程按符合筛选条件的 PR 建立会话，并持续接收评论和 CI 更新；文中列举待办分流、文档同步、部署检查和定制代码审查等用法，运行会消耗订阅额度并受每日次数限制。

**阅读价值：**可帮助团队把重复开发工作映射为定时、API 或仓库事件触发的流程，并在设计自动化前核算额度与会话组织方式。

**证据与限制：**所列流程是应用模式，不构成修复成功率或部署安全性的实证；当时 webhook 从 GitHub 起步，正文虽列出 Ultra 可用，却未明确其每日次数上限。

[原文](https://claude.com/resources/articles/introducing-routines-in-claude-code)
