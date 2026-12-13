---
article_id: cee4bb7f93fa6961fd10
source_content_hash: cf894035caf09ba14568e47da1b24592d2332b9c863342ea7bcf5c4d31fcbc62
generated_at: '2026-12-13T12:36:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cf894035caf09ba14568
source_anchor: sandboxing safely reduces permission prompts by 84%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:56+00:00'
  source_content_hash: cf894035caf09ba14568e47da1b24592d2332b9c863342ea7bcf5c4d31fcbc62
  reading_scope: full_text
---

# Claude Code 沙箱化：超越权限弹窗的安全与自主性改进

博客介绍 Claude Code 新增两项基于沙箱的功能：沙箱化 bash 工具（以研究预览形式提供并开源）和可在云端隔离沙箱中运行的 Claude Code on the web。沙箱通过操作系统级机制（Linux bubblewrap、macOS seatbelt）实现文件系统隔离与网络隔离，在预设边界内让 Claude 免于逐次权限确认；官方内部使用数据显示沙箱可将权限弹窗减少 84%。Claude Code on the web 还通过自定义代理处理 git 交互，确保 git 凭据等敏感信息不进入沙箱。

**阅读价值：**了解如何用 /sandbox 命令启用沙箱化 bash 工具以减少权限弹窗并降低提示注入风险；自建代理的开发者可参考其开源的 sandbox-runtime，借鉴文件系统与网络双重隔离的设计，以及云端沙箱中凭据隔离与作用域凭据代理的实现方式。

**证据与限制：**84% 的权限弹窗减少幅度来自 Anthropic 内部使用数据，属企业自报；沙箱化 bash 工具当时处于 beta 研究预览阶段，功能与配置细节以官方文档为准；沙箱降低提示注入影响但不消除提示注入本身。

[原文](https://www.anthropic.com/research/claude-code-sandboxing)
