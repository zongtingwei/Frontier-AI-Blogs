---
article_id: e51626a89019671c6737
source_content_hash: d1885833a8c1f81ec65e671c7f7c41ffc2c10388c7d82c6dbf589f9e48a6fd76
generated_at: '2026-12-16T03:44:38+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: d1885833a8c1f81ec65e
source_anchor: An SSH session runs Claude Code on a remote machine you manage.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T03:44:38+00:00'
  source_content_hash: d1885833a8c1f81ec65e671c7f7c41ffc2c10388c7d82c6dbf589f9e48a6fd76
  reading_scope: full_text
---

# Claude Desktop 的 SSH 会话正式发布

博客介绍，Claude Desktop 的 Code 标签页中 SSH 会话当时已正式发布，可在用户管理的远程 Linux、macOS 或 Windows 机器上运行 Claude Code。用户通过提示框下的环境选择器添加 SSH 连接并选择远程文件夹；当时支持 Pro、Max、Ultra、Team 和 Enterprise 方案。

**阅读价值：**可据此在可信远程机器上启动 Claude Code 会话，并快速确认连接入口、支持的操作系统和当时所需订阅方案。

**证据与限制：**Claude Code 以用户本人身份登录并执行命令，因此仅适用于可信机器；博客未提供安全隔离或性能测试，可用性描述不代表当前状态。

[原文](https://claude.com/changelog/ssh-sessions-in-claude-desktop-are-generally-available)
