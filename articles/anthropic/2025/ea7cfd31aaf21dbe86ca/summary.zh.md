---
article_id: ea7cfd31aaf21dbe86ca
source_content_hash: c13aee49b5d3bc8cfea8493cafee29f0b9a498d9f4deb60092d28611fd2d7125
generated_at: '2026-12-13T12:37:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c13aee49b5d3bc8cfea8
source_anchor: multi-agent system with Claude Opus 4 as the lead agent and Claude
  Sonnet 4 subagents outperformed single-agent Claude Opus 4 by 90.2%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:31+00:00'
  source_content_hash: c13aee49b5d3bc8cfea8493cafee29f0b9a498d9f4deb60092d28611fd2d7125
  reading_scope: full_text
---

# Anthropic 介绍构建多智能体研究系统的经验

博客介绍 Anthropic 构建 Claude Research 功能的多智能体系统：LeadResearcher 分析查询并拆解任务，并行生成子智能体各自搜索，CitationAgent 负责标注引用来源。内部评测显示，以 Claude Opus 4 为主智能体、Claude Sonnet 4 为子智能体的多智能体系统在内部研究评测中比单智能体 Opus 4 高 90.2%；在 BrowseComp 评测中 token 用量解释了约 80% 的性能差异。文中总结了提示工程原则（教会协调者委派、按查询复杂度分配资源、并行工具调用等）与生产可靠性工程实践。

**阅读价值：**为构建多智能体系统提供具体可借鉴的架构模式、提示工程与评测方法，如 LLM-as-judge 评分准则、小样本快速起步评测、错误恢复与彩虹部署等实践。

**证据与限制：**性能数据来自 Anthropic 内部评测和 BrowseComp 基准，属于企业自报结果；系统当时同步执行子智能体存在瓶颈；作者指出编码等低并行化任务并不适合该架构。

[原文](https://www.anthropic.com/research/multi-agent-research-system)
