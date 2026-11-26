# Anthropic 将 Messages API 从 Python 迁移到 Rust：以生产系统作验证器

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-25

Anthropic 官方博客介绍其 Messages API（客户与 Claude Code 等应用访问 Claude 的主入口）从 Python 迁移到 Rust 的过程。核心难点是验证而非生成：Python 版持续变化、模型输出非确定性、且不能读取用户请求。团队用影子测试（shadowing），让模型只运行一次并回放输出给 Rust，通过检查点定位差异步骤、用指纹区分不同 bug，并建立内循环（沙盒快速验证）、外循环（生产流量验证）和记忆循环（沉淀规则与检查）三类验证闭环，由 Claude 代理自动修复差异，工程师在 PR 审核等关键节点把关。官方报告结果显示每请求 CPU 约降低 70%，首 token 中位耗时约降 20%，内存每请求降超 80%，且未中断服务。

### 用途

提供了将生产系统整体重写时以旧系统为 oracle 做差分验证的完整工程方法，包括影子测试、检查点、指纹分组、多级验证循环与代理记忆机制，可参考用于大规模代码迁移、代理自动化修复流程及'验证成为瓶颈'场景的系统设计。

### 证据与限制

数据为 Anthropic 官方自报结果，仅基于其 Messages API 场景与 2024–2026 年的流量和代码统计；方法依赖可逐步比较的请求处理流水线，对不可重放或非流式系统适用性未验证；性能数字随具体负载和部署时间变化，不代表通用结论。

[原文](https://www.anthropic.com/research/migrating-api-to-rust)
