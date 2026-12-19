---
article_id: d4e674cb4bd7749600a6
source_content_hash: 55d5d86df7b74b975aa4e8d4561525088e93a8878b13aafdfaa5ddbbbdc881d3
generated_at: '2026-12-19T06:29:38+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 55d5d86df7b74b975aa4
source_anchor: Starting February 16, 2027, auto mode will require server-side safety
  checks, and client-side checks will stop working.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:38+00:00'
  source_content_hash: 55d5d86df7b74b975aa4e8d4561525088e93a8878b13aafdfaa5ddbbbdc881d3
  reading_scope: full_text
---

# Auto 模式将于 2027 年 2 月 16 日改用服务端安全检查

公告称，自 2027 年 2 月 16 日起，auto 模式必须经服务端安全检查，客户端检查将停止工作。继续使用需升级 Claude Code 2.1.345 或更高版本、Claude Desktop 19.9903.1 或更高版本；网关须原样转发请求和响应并路由到 Claude 模型。脚本、CI 和自托管 runner 还需更新 Claude Code、TypeScript Agent SDK 0.3.345+、Python Agent SDK 0.2.192+、GitHub Actions @v1 或 v1.0.298+，runner 应删除 CLAUDE_CODE_AUTO_MODE_SERVER=0。

**阅读价值：**提供按 Claude 产品、网关、脚本、CI 和自托管 runner 分类的迁移清单，便于在变更前排查版本、转发和环境变量配置。

**证据与限制：**这是当时公告的未来变更。Claude Code 2.1.345+ 中关闭服务端检查的设置将失效，自托管 runner 仍须手动删除；未满足要求可能失去 auto 模式或发生任务失败，有时没有明确错误。

[原文](https://claude.com/changelog/auto-mode-changes-february-16)
