---
article_id: 769a7338a0018a03d2cd
source_content_hash: 4a16dfc0b131a42c8b6a6c7a8b9823ebd3244619584057c635deb2ee223a2a91
generated_at: '2026-11-13T07:16:12+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 4c72897c3a93f1
source_anchor: you can generate Figma design files from Codex using the Figma MCP
  server.
validation: schema, Chinese text, exact source anchor, source version
---

# 使用 Codex 与 Figma 构建并迭代前端界面

文章介绍当时通过 Figma MCP server 连接 Codex 与设计画布的双向流程：从 Figma 选区链接获取布局、样式和组件上下文，用于生成代码；也可捕获本地或公开服务器上运行的界面，生成可编辑的 Figma 画框。团队随后可在画布中调整组件、变量、布局和交互，再将设计上下文交回 Codex，形成设计与实现往返迭代的工作方式。

**阅读价值：**提供从设计到代码、从运行界面回到设计文件的操作路径，适合参考如何复用现有设计系统、比较界面方案并组织设计与开发协作。

**证据与限制：**属于功能与流程教程，未提供界面还原准确率、代码质量或效率的对照测试；界面捕获需要先运行应用，正文也未证明往返过程能自动、无损地同步全部交互和实现细节。

[原文](https://developers.openai.com/blog/building-frontend-uis-with-codex-and-figma)
