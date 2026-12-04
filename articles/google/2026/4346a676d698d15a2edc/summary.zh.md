---
article_id: 4346a676d698d15a2edc
source_content_hash: 43150a96d1d4c8e210a4b7183575667de5f37165d84b09a40e9a6e42b44a85ed
generated_at: '2026-12-04T02:20:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 43150a96d1d4c8e210a4
source_anchor: mid-conversation system instruction and tool changes are available
  in preview in the
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T02:20:34+00:00'
  source_content_hash: 43150a96d1d4c8e210a4b7183575667de5f37165d84b09a40e9a6e42b44a85ed
  reading_scope: full_text
---

# Gemini API 推出对话中途系统指令与工具更新预览

博客介绍 Gemini API 的 Interactions API 在公开预览中支持对话中途发送 system_input 步骤，可携带与顶层系统指令同等级的新规则，并按 turn 更新 added_tools/removed_tools，而无需重写指令或破坏提示缓存。开发者需保持顶层 system_instruction 和 tools 列表不变，在 user_input 前插入 system_input，后续冲突指令以最新为准。每轮限一个 system_input，工具更新目前仅支持函数工具，不支持 MCP 服务器工具。

**阅读价值：**帮助开发者构建长对话代理时中途变更权限、规则和可用工具，同时复用缓存以降低成本与延迟；文中提供了 Python 代码示例展示指令注入和工具增删的具体用法，可用于实现会话级权限切换、运维状态变更和大工具目录按需加载。

**证据与限制：**功能处于公开预览阶段（v1beta 端点，面向所有 Gemini 4 模型），Gemini Enterprise Agent Platform 支持当时尚未推出。system_input、added_tools、removed_tools 只是编排控制手段，应用后端仍须对每次函数调用做授权，且不应把不可信的外部或终端用户内容写入 system_input。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates)
