# n8n 用 Claude 构建对话式 AI Workflow Builder 的案例

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

博客介绍了 n8n 基于 Claude 构建 AI Workflow Builder 的官方案例：用户用自然语言描述需求，Claude 通过离散的工具调用逐个添加、连接和配置节点，替代原本在 n8n 界面与外部 LLM 之间来回切换的双标签工作方式。该产品从概念到上线约用两个月，后演化为多智能体架构；官方报告称可减少约 80% 的工作流构建工作量，首个工作流生成约需三分钟，而手动搭建通常需 10-30 分钟。团队在多个模型评测中认为 Claude 在指令遵循和工具调用方面表现最佳。

### 用途

对想用 LLM 生成结构化工作流或做函数调用编排的开发者，案例给出了具体架构选择：不直接生成完整 JSON，而是用工具调用分步组装节点，以规避模型对完整 schema 的理解限制；也可借鉴其提示词缓存、速率限制和多智能体拆分等工程实践。

### 证据与限制

数据来自 n8n 团队自报，为单一厂商客户案例，未提供第三方评测或统计口径；80% 工作量削减、三分钟生成时间等数字无法独立验证；基于代码生成的新方法仅处于早期实验阶段，效果未正式发布。

[原文](https://claude.com/customers/n8n)
