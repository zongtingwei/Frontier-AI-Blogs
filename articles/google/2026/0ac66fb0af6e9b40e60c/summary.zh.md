---
article_id: 0ac66fb0af6e9b40e60c
source_content_hash: 3052311930a5bd2cade6a23b798bde0eed47295895655e2174aadfc8991d6863
generated_at: '2026-11-16T11:31:59+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 3052311930a5bd2cade6
source_anchor: However, if a user adds a specific source to their prompt, that source
  will be used in Gemini's response.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:59+00:00'
  source_content_hash: 3052311930a5bd2cade6a23b798bde0eed47295895655e2174aadfc8991d6863
  reading_scope: full_text
---

# Workspace Intelligence 引入跨应用上下文与管理员数据源控制

博客介绍 Workspace Intelligence，利用 Gmail、Chat、Calendar 和 Drive（含 Docs、Sheets、Slides）的数据为 Gemini 提供工作上下文，减少每次查询手动补充资料的需要。该系统当时默认开启，管理员可按域、组织部门或群组禁用指定数据源，终端用户没有单独设置；禁用会停止主动搜索该来源，但用户在提示中明确指定的文件或来源仍可用于回答。

**阅读价值：**可帮助管理员区分自动检索范围与用户主动指定材料的使用范围，在规划跨应用 AI 功能时设置数据源策略。

**证据与限制：**禁用数据源不等于全面阻止 Gemini 使用该来源内容。官方声明系统遵循用户既有访问权限，数据不用于训练生成式 AI 模型或广告；这些属于产品隐私承诺，原文未附独立审计。公告面向列出的 Workspace 版本和附加许可，计划从2026年4月22日起在1至3天内推出。

[原文](https://workspaceupdates.googleblog.com/2026/04/introducing-workspace-intelligence-with-admin-controls.html)
