---
article_id: c0584c4b13c6b09831a3
source_content_hash: 84d3b3a3afa1354f8d199556ead532d107cad126c0b8d903076bdc9e47512760
generated_at: '2026-11-16T12:56:22+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 84d3b3a3afa1354f8d19
source_anchor: 由於我們將 Gemini CLI 打造成一個能與任何工具鏈整合的輕量級協調器
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:56:22+00:00'
  source_content_hash: 84d3b3a3afa1354f8d199556ead532d107cad126c0b8d903076bdc9e47512760
  reading_scope: full_text
---

# Gemini CLI 整合至 Zed 代码编辑器

博客宣布开源命令行工具 Gemini CLI 正式整合至高效能开源代码编辑器 Zed，将 Gemini 模型带入其 Rust 编辑环境。整合后支持即时生成与重构代码、标注代码即获解释、在 Zed 集成终端中直接对话；AI 代理的进度可实时追踪，改动以 diff 形式呈现在审查界面中，可像审 pull request 一样检视、接受或修改，并可将文档或 API 规格的 URL 作为代理的额外上下文。博客称 Gemini CLI 推出八周内已合并超过 1,000 个 pull request。

**阅读价值：**帮助开发者了解该整合的具体工作流程（代码审查式 diff 检视、终端对话、URL 上下文）以及 Gemini CLI 的扩展机制与参与社区贡献的途径。

**证据与限制：**为产品发布博客，1,000 个 pull request 为官方自报数据；功能表现以整合发布时为准。

[原文](https://blog.google/intl/zh-tw/products/cloud/beyond-the-terminal-gemini-cli-comes-to-zed)
