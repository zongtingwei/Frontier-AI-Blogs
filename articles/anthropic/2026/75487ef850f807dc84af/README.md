# Claude Managed Agents 内置记忆功能（公测）介绍

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-23

博客介绍 Claude Managed Agents 的内置记忆层已开放公测，让智能体跨会话学习。记忆以文件形式挂在文件系统上，可复用 bash 与代码执行能力；支持按权限范围共享记忆库、审计日志、版本回滚、内容抹除，并可通过 API 导出独立管理。文中列举 Netflix、Rakuten、Wisedocs、Ando 四家团队用法，如 Rakuten 报告首过错误减少 97%，Wisedocs 报告文档验证提速 30%。

### 用途

了解该内置记忆功能的架构（文件系统挂载）、企业级控制能力（权限、审计、回滚、API 导出）以及多家公司报告的实际使用场景与效果数据，可用于评估是否在多会话智能体工作流中采用记忆层而非自建检索基础设施。

### 证据与限制

该功能当时处于公测阶段，能力与接口可能调整；97% 错误下降、27% 成本下降、34% 延迟下降、30% 提速均为企业自报数据，未附独立验证；记忆优化针对内部基准测试，普适效果未知。

[原文](https://claude.com/resources/articles/claude-managed-agents-memory)
