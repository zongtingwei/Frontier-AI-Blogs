---
article_id: 348440fa7e4c42e5775b
source_content_hash: de6b4e15c662589ff6f498014fbba6ad3157e6f244faf164f0bb365f27934996
generated_at: '2026-12-14T12:39:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: de6b4e15c662589ff6f4
source_anchor: ask Claude about recent commands you ran in the integrated terminal
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:39:57+00:00'
  source_content_hash: de6b4e15c662589ff6f498014fbba6ad3157e6f244faf164f0bb365f27934996
  reading_scope: full_text
---

# VS Code 扩展新增终端命令与打开标签查询

博客介绍 VS Code 扩展中 Claude 现在可读取集成终端最近的命令及输出，以及当前在标签页中打开的文件，用户可直接在聊天面板询问如“为什么构建失败”而无需复制错误信息。Auto（默认）、Plan 或 Bypass 权限模式下 Claude 可能不经询问即查询；Manual 或 Accept edits 模式下会先询问。可通过权限规则要求每次查询都需批准，或关闭对终端命令、打开标签或两者的访问。

**阅读价值：**帮助使用 VS Code 扩展的开发者快速了解该读取功能的作用范围、各权限模式下的行为差异，以及如何通过权限规则控制或禁用终端命令与打开标签的访问。

**证据与限制：**某些环境不可用，包括使用第三方提供商或关闭遥测的情况。功能行为以博客当时的变更说明为准。

[原文](https://claude.com/changelog/vs-code-reads-terminal-and-tabs)
