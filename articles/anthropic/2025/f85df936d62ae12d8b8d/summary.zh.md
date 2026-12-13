---
article_id: f85df936d62ae12d8b8d
source_content_hash: 4d5d79966ec921f07a1500d092c79cb948db73a92e45d7c9b45765b6351eeb93
generated_at: '2026-12-13T12:37:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4d5d79966ec921f07a15
source_anchor: Filesystem isolation, which ensures that Claude can only access or
  modify specific directories
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:03+00:00'
  source_content_hash: 4d5d79966ec921f07a1500d092c79cb948db73a92e45d7c9b45765b6351eeb93
  reading_scope: full_text
---

# Claude Code 沙箱化：超越权限弹窗的安全与自主运行

博客介绍 Claude Code 从逐条权限批准模式转向基于操作系统级特性的沙箱方案，包含两项新功能：一是沙箱化 bash 工具（研究预览、部分开源），通过文件系统隔离限制可访问目录、通过网络隔离仅允许经代理连接已批准域名，基于 Linux bubblewrap 和 MacOS seatbelt 实现；二是 Claude Code on the web，在云端隔离沙箱中运行会话，git 凭证经自定义代理以作用域凭证验证，敏感凭证不进入沙箱。博客说明有效的沙箱需要文件系统与网络隔离并用，否则被注入的代理可能窃取文件或外传数据。

**阅读价值：**可用于了解如何在 Claude Code 中通过 `claude --sandbox` 配置沙箱以减少权限弹窗、防范提示注入导致的文件修改与数据外泄，以及自建 agent 时参考其开源沙箱运行时限制进程可访问的目录和网络域名。

**证据与限制：**沙箱化 bash 工具当时为研究预览阶段，部分开源链接在文中尚为占位符；安全效果依赖于文件系统与网络隔离同时启用及用户正确配置允许的路径与域名，博客未提供量化安全评测数据。

[原文](https://claude.com/resources/articles/beyond-permission-prompts-making-claude-code-more-secure-and-autonomous)
