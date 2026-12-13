---
article_id: 41ad18313c0c1281c92f
source_content_hash: 42449674a972c4719f3ad259fa8ae7aeb89edb453e5c0718013d776ba748d6f4
generated_at: '2026-12-13T12:36:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 42449674a972c4719f3a
source_anchor: let you preview running apps, auto-review code, auto-fix and merge
  PRs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:03+00:00'
  source_content_hash: 42449674a972c4719f3ad259fa8ae7aeb89edb453e5c0718013d776ba748d6f4
  reading_scope: full_text
---

# Claude Code 桌面端新增预览、代码审查与 PR 自动合并功能

博客介绍 Claude Code 桌面端更新：可在桌面界面启动开发服务器并预览运行中的应用，Claude 会查看 UI、读取控制台日志并自动迭代修复错误，用户还可选中视觉元素直接反馈。新增“Review code”按钮可对本地 diff 进行自动审查并在 diff 视图中留下内联评论；针对 GitHub 托管代码可监控 PR 状态（基于 GitHub CLI），启用 auto-fix 自动修复 CI 失败、启用 auto-merge 在检查通过后自动合并。会话可通过 /desktop 命令或“Continue with Claude Code on the web”在桌面、网页与移动端之间迁移。

**阅读价值：**了解 Claude Code 桌面端的最新工作流功能与使用方式：在单一界面完成写码、预览、审查、PR 监控与合并，减少在浏览器、终端与 GitHub 之间的切换；适合需要评估或采用该工具开发流程的开发者。

**证据与限制：**内容为 Anthropic 官方产品发布介绍，功能描述以博客发布时为准；auto-fix 与 auto-merge 的实际效果依赖 CI 配置与具体代码情况，博客未提供成功率或评测数据。

[原文](https://claude.com/resources/articles/preview-review-and-merge-with-claude-code)
