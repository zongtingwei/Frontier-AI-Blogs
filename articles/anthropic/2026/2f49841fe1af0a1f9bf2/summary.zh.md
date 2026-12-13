---
article_id: 2f49841fe1af0a1f9bf2
source_content_hash: d4783d77f7abce72e805e83dd1d03ef62827cbfa92f7cb7240f0f1c6e18b5e87
generated_at: '2026-12-13T12:36:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d4783d77f7abce72e805
source_anchor: Skills are folders containing instructions, scripts, and resources
  that Claude discovers and loads dynamically
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:01+00:00'
  source_content_hash: d4783d77f7abce72e805e83dd1d03ef62827cbfa92f7cb7240f0f1c6e18b5e87
  reading_scope: full_text
---

# Claude 官方解释：Skills 与提示词、Projects、MCP、subagents 的区别与组合使用

博客介绍 Skills 是包含指令、脚本和资源的文件夹，采用渐进式披露机制：先加载约 100 token 的元数据，匹配后加载完整指令（<5k token），附属文件按需加载。文章对比各组件定位：prompts 提供单次会话内指令，Projects 提供项目内持久背景知识（200K 上下文，接近上限时启用 RAG 扩容至约 10 倍），subagents 是拥有独立上下文窗口和工具权限的专用助手（Claude Code 与 Agent SDK），MCP 负责连接外部数据源。核心区分是 Projects 说“需要知道什么”，Skills 说“怎么做”；MCP 管连接，Skills 管流程知识。

**阅读价值：**用于为具体任务选择合适的 Claude 构建组件：重复输入相同提示词时改用 Skill；需跨会话背景知识用 Projects；需独立执行和工具限制用 subagents；需访问外部数据用 MCP。文中还给出竞争分析研究代理的分步示例（Project + MCP + Skill + subagents 组合）和五工具对比表，可直接照搬搭建。

**证据与限制：**为官方产品文档，介绍当时 Claude 各产品线（Claude.ai、Claude Code、API/Agent SDK）的功能与计划限制（如 Projects 仅限付费计划、subagents 仅限 Claude Code/SDK），功能可用性可能随版本更新变化。文中工作流示例为演示用途，未提供实测效果数据。

[原文](https://claude.com/resources/articles/skills-explained)
