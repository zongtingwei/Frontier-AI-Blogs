# Decagon 基于 OpenAI 模型实现大规模全自动客服支持

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-10-29

博客介绍 Decagon（2023 年成立）为 Curology、Duolingo、Notion、Substack 等公司自动化客服，组合使用 GPT-3.5、GPT-4、4o、4 Turbo 与 o1-mini 等模型覆盖客户服务全流程。其做法包括微调 GPT-3.5 在 RAG 流程前改写客户查询、用 GPT-4 处理复杂决策与 API 请求，并快速对新模型做评估；官方报告称其最大客户的全球支持中有 91% 无需人工介入，新客户核心基础设施可在数天内上线。

### 用途

了解多模型分工与微调在客服自动化中的实际配置方式，以及模型评估驱动的选型流程，可作为构建类似 AI 客服系统的参考。

### 证据与限制

91% 自动处理率为 Decagon 方面自报，博客未给出第三方验证；内容为企业案例宣传，不提供具体技术细节或实施方法。

[原文](https://openai.com/index/decagon)
