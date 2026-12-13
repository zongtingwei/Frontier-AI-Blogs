# Smartsheet 案例研究：用 Claude 构建对话式 AI 工作管理

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

案例研究介绍 Smartsheet 在2026年初通过 Amazon Bedrock 将 Claude 部署到三个层面：面向客户的 MCP Connector（30天内1.76百万次工具调用、1400+组织使用，48%使用用于创建表格、更新行等操作而非仅查询）、工程团队的 Claude Code（500+工程师发布3倍代码、合并PR多31%、周期时间降28%），以及全员 Claude Enterprise（2.5周内49%员工活跃使用）。此外，prompt caching 使API运营成本降60%、延迟改善20%，Claude 驱动的代理自动处理30%的IT工单。

### 用途

了解企业级多场景部署 Claude 的具体做法与量化结果，包括通过 Bedrock 治理、MCP 连接器设计、9-agent SDLC 模板及 token 用量与工程产出挂钩的评估方式，可作为企业引入 AI 的参考案例。

### 证据与限制

数据来自 Smartsheet 与 Anthropic 的客户案例自报，时间为2026年初，非独立审计结果；代码产出、成本节约等为该公司内部统计，效果因组织而异，不构成对其他企业的效果承诺。

[原文](https://claude.com/customers/smartsheet)
