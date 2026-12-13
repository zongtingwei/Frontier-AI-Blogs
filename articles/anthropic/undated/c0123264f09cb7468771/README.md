# Spotify 的异步编码实践与 Honk 代理架构

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

这篇访谈记录 Spotify 将 Claude Code 与内部 Honk 用于异步编码的实践：Honk 以 Claude Agent SDK 在 Kubernetes 中运行，可调用内部工具并执行 Linux、macOS 构建及模拟器测试。博客称，Spotify 当时 73% 的 PR 由 AI 撰写、PR 频率提升逾 75%，并通过测试自动化、代码所有权和标准化支撑自动合并与多代理开发；非工程师也能在一两小时内制作原型。

### 用途

为大型多仓库团队设计代理编码平台提供参考，涵盖工具权限、CI 与设备验证、自动合并前的测试建设，以及将 PR、部署和工作项连接到用户价值的 ROI 度量思路。

### 证据与限制

数据与效果均为 Spotify 高管在访谈中的企业自报，未提供对照实验、完整统计口径或独立审计；PR 数量和原型速度不等于代码质量、用户价值或收入提升，且成效依赖其既有测试、标准化和基础设施，不能直接外推。

[原文](https://claude.com/customers/spotify-boris-office-hours)
