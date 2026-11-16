---
article_id: ecda44a79d6b631e38c2
source_content_hash: 4e81454fda3031a06bd56eaa93a07a89ca196e16f4ed5b4d1b4ae022fde8279f
generated_at: '2026-11-16T11:08:05+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4e81454fda3031a06bd5
source_anchor: you call a single endpoint and Gemini handles reasoning, code execution,
  package installation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:08:05+00:00'
  source_content_hash: 4e81454fda3031a06bd56eaa93a07a89ca196e16f4ed5b4d1b4ae022fde8279f
  reading_scope: full_text
---

# Gemini API 托管智能体更新：后台任务、远程 MCP 与自定义函数调用

博客介绍 Gemini API 托管智能体（Managed Agents）的四项新功能：通过 background: true 实现服务器端异步后台执行并轮询状态；直接连接远程 MCP 服务器访问私有数据库或内部 API；自定义函数与沙箱内置工具并用，内置工具在服务器自动执行，自定义函数转为 requires_action 由客户端执行；通过 environment_id 传入新网络配置以刷新凭证且保留沙箱文件状态。示例基于 @google/genai JavaScript SDK。

**阅读价值：**开发者可据此构建不阻塞应用的长时异步智能体任务，将远程 MCP 工具与 Google Search、代码执行混合编排，并在长期任务中安全轮换过期令牌。

**证据与限制：**内容基于博客发布时的预览功能（如 antigravity-preview-05-2026 智能体），具体行为以官方文档为准；示例为 JavaScript SDK，Python/cURL 需参考其他文档。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/expanding-managed-agents-gemini-api)
