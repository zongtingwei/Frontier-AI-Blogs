---
article_id: 0a64c5173904ecaa68d7
source_content_hash: cf47a1903cb51f4de2d1de28e15dbc018829798442bf63c14f73446ca0828b66
generated_at: '2026-12-13T12:36:55+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cf47a1903cb51f4de2d1
source_anchor: you can assign multiple coding tasks to Claude that run on Anthropic-managed
  cloud infrastructure
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:55+00:00'
  source_content_hash: cf47a1903cb51f4de2d1de28e15dbc018829798442bf63c14f73446ca0828b66
  reading_scope: full_text
---

# Claude Code on the web：浏览器端云端编码任务介绍

博客介绍 Claude Code on the web 测试版，用户可在浏览器连接 GitHub 仓库并委派编码任务，由 Anthropic 托管的云基础设施执行。每个会话在隔离沙箱中运行，支持实时进度跟踪、中途调整方向、跨仓库并行多任务以及自动创建 PR。还提供 iOS 应用早期预览，并支持自定义沙箱网络配置。

**阅读价值：**了解云端编码会话的适用场景（如回答项目结构问题、修复 bug、后端改动配合测试驱动开发）及其沙箱安全机制，便于决定是否将部分编码工作迁移到云端并行执行。

**证据与限制：**产品处于研究预览阶段，仅向 Pro 和 Max 用户开放，与 Claude Code 其他使用共享速率限制；功能细节以后续文档为准。

[原文](https://claude.com/resources/articles/claude-code-on-the-web)
