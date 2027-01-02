---
article_id: 8147e5470addb19351bc
source_content_hash: 50cd7b643543d8fa07968f54142460522dfcf9405968d3039f6c2d48bee109dd
generated_at: '2027-01-02T14:28:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 50cd7b643543d8fa0796
source_anchor: 'packages three things: skills (instructions and domain knowledge for
  the task), connectors'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2027-01-02T14:28:09+00:00'
  source_content_hash: 50cd7b643543d8fa07968f54142460522dfcf9405968d3039f6c2d48bee109dd
  reading_scope: full_text
---

# Anthropic 面向金融服务的十个 Claude Agent 模板

博客介绍 Anthropic 发布十个可直接运行的金融 agent 模板，覆盖 pitchbook 制作、KYC 筛查、月末结账等工作，每个模板包含 skills、connectors 和 subagents 三部分，可作为 Claude Cowork 或 Claude Code 的插件使用，或作为 Claude Managed Agents 的 cookbook。同时博客介绍 Claude 通过 Microsoft 365 加载项可在 Excel、PowerPoint、Word 和 Outlook（即将推出）间传递上下文，并新增 Dun & Bradstreet、Guidepoint、Third Bridge 等连接器及 Moody's 的 MCP 应用。

**阅读价值：**金融团队可按博客列出的十个模板（如 Pitch builder、KYC screener、Month-end closer）选择对应场景，在金融服务 marketplace 获取插件或 cookbook 快速部署；也可了解各连接器接入的数据类型，判断是否与现有研究或合规件工作流匹配。

**证据与限制：**博客为产品发布公告，效率收益与模板效果均为厂商自述；64.37% 为 Vals AI Finance Agent 基准分数且官方称配 Claude Opus 4.7 使用。Managed Agents 处于公开测试阶段，Outlook 加载项当时尚未正式推出；连接器和 MCP 应用仅面向付费计划的共同客户。用户需审查和批准 Claude 的输出后才能交付或执行。

[原文](https://www.anthropic.com/news/finance-agents)
