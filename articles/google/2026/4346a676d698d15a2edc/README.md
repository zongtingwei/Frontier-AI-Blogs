# Gemini API 推出会话中途系统指令与工具更新（预览）

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-03

博客介绍 Gemini Interactions API 在预览阶段支持会话中途发送 system_input 步骤，可随时更新系统指令，并通过 added_tools 和 removed_tools 动态增删函数工具，同时保持此前轮次的 prompt 缓存有效。此前开发者只能将指令伪装成用户消息（权威性不足）或重写顶层指令/工具（导致缓存失效、增加成本和延迟）。system_input 与顶层系统指令同等生效、优先于用户消息，冲突时以最新指令为准；该功能以公共预览形式面向所有 Gemini 4 模型开放，指令 token 按标准输入费率计费，无单独费用。

### 用途

开发者可在多轮智能体中实现会话中途的规则更新、权限切换、工具增删和长程指令强化，示例代码展示了 Python SDK 的具体调用方式，包括在 user_input 前插入 system_input 步骤及检索审计追踪。

### 证据与限制

功能处于公共预览阶段，仅支持通过 v1beta 端点的函数工具更新，不支持 MCP server 工具；每轮限用一个 system_input 步骤且须置于 user_input 之前；博客强调其仅为编排控制手段，应用后端仍须对每次函数调用做授权验证，且不应将不可信的用户内容放入 system_input。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates)
