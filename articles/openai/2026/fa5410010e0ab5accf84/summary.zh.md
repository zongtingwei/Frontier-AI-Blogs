---
article_id: fa5410010e0ab5accf84
source_content_hash: 08c83f47c86293df502f941cc0b0cda9b707e51e8ae7dc39ce6d3c3ddba4cc11
generated_at: '2026-11-13T07:06:45+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 58d89e5601c213
source_anchor: Our agent is a custom internal-only tool (not an external offering)
validation: schema, Chinese text, exact source anchor, source version
---

# 揭秘 OpenAI 自建的内部数据智能体

文章介绍 OpenAI 基于 GPT‑5.2 构建的内部数据智能体，通过自然语言完成找表、查询和报告生成。系统结合元数据、历史查询、Codex 提取的建表代码语义、组织文档及可编辑记忆，并按需查询实时数据。官方采用人工编写的标准 SQL 及结果集评测质量，同时继承用户既有权限，展示分析假设、执行步骤和底层结果供核验。

**阅读价值：**为企业数据智能体提供架构参考，尤其涉及代码语义补充、分层检索、记忆维护、结果评测和权限透传。

**证据与限制：**这是内部定制工具，并非对外产品；提速和质量提升主要来自官方经验描述，文中未提供系统性的对照评测数据。

[原文](https://openai.com/index/inside-our-in-house-data-agent)
