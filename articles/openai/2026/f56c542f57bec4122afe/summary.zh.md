---
article_id: f56c542f57bec4122afe
source_content_hash: 1f9e1efe45789f2fbd694863479a2b4aeb4ec97910c1d638b53af0c5293c6855
generated_at: '2026-12-18T01:55:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1f9e1efe45789f2fbd69
source_anchor: Create reusable workflows that guide ChatGPT through recurring tasks.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:55:51+00:00'
  source_content_hash: 1f9e1efe45789f2fbd694863479a2b4aeb4ec97910c1d638b53af0c5293c6855
  reading_scope: full_text
---

# OpenAI Academy：使用 Skills 创建可复用工作流

博客介绍 ChatGPT 的 Skills 功能：用户可定义包含名称描述、SKILL.md 工作流说明和资源（模板、示例、工具访问）的可复用流程，使重复任务无需每次重新说明步骤与格式。构建流程分为四步：确定可重复任务、用“Build me a skill…”提示词让 ChatGPT 起草指令、审查并安装到工作区、在日常使用中自动触发或通过 @-mention 选用。SKILL.md 为 Markdown 纯文本的开源标准，可跨工具共享与版本化；skills、GPTs 与 projects 分别承担任务流程、目标导向定制和团队协作功能。

**阅读价值：**可按四步流程为自己的重复任务编写技能，博客的用例表给出市场、销售、财务、工程、法务、HR 等部门在可复用流程、工具型和规范型三类技能下的具体示例，可直接参考套用；设计建议是拆成小技能组合而非一个大型端到端技能。

**证据与限制：**该功能描述以博客发布时的工作区设置为准，技能共享与安装由 workspace owner 控制是否可用；文中部门用例仅为建议性提示词示例，效果取决于用户输入与所连接数据源，博客未提供实测结果。

[原文](https://openai.com/academy/skills)
