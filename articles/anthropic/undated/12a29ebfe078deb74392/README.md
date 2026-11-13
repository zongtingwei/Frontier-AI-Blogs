# Augment 借助 Google Cloud 上的 Claude 理解复杂代码库

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 Augment 将 Google Cloud 上的 Claude 与其他五至六个模型结合，为企业代码库提供问答、变更影响分析、代码复用、文档生成和关联修改提示。其方案强调理解百万行代码中的依赖关系，并结合访问验证与云端基础设施保护客户数据。公司报告熟悉代码所需时间从数周缩短至一两天，另有客户将原估四至八个月的项目在两周内完成。

### 用途

帮助评估企业编程助手的代码上下文能力，尤其是依赖识别、已有组件复用和跨数据库、API、文档的变更传播。

### 证据与限制

项目提速来自单一客户的实际用时与事前估算比较，并非受控实验；平台包含多个模型，无法把全部收益归因于 Claude，安全描述也不等同于零风险保证。

[原文](https://claude.com/customers/augment-code)
