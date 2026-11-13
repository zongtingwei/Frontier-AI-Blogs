---
article_id: 38c43325a50c50c6e03f
source_content_hash: 8d7fc61ce832758003c2cae99e9129d9c18f0dd86c5a4f409b682f984bc60e7c
generated_at: '2026-11-13T07:32:50+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 629771e6711d5d
source_anchor: When building applications with LLMs, we recommend finding the simplest
  solution possible
validation: schema, Chinese text, exact source anchor, source version
---

# 构建有效的 AI 代理

文章总结 Anthropic 与客户构建代理的经验，区分预设代码路径的工作流和由模型动态决定步骤、工具使用的代理，建议从最简单方案开始。文中介绍提示链、路由、并行、协调者与工作者、评估优化循环等模式，并强调环境反馈、清晰工具接口、停止条件和人工监督；只有评测证明复杂度带来收益时，才逐步增加自主性。

**阅读价值：**提供依据任务可分解性、开放程度和评价标准选择架构的实用框架，并给出工具参数、防错设计与接口测试建议。

**证据与限制：**建议主要来自工程经验和案例，并非各模式优劣的统一对照实验；自主代理可能增加成本和累积错误，页面也注明部分工具生态描述已发生变化。

[原文](https://www.anthropic.com/research/building-effective-agents)
