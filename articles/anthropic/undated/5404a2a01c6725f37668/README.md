# CircleCI 基于 Claude 构建代码验证代理 Chunk 的案例研究

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

该案例研究介绍 CircleCI 使用 Claude Agent SDK 构建自主 AI 代理 Chunk，用于识别并修复 CI/CD 维护问题。Chunk 以闭环方式运行：接收自然语言任务后生成修复，由 CircleCI 流水线验证，失败则重试，最终向客户输出已通过 CI 验证的 pull request。博客报告 Smarter Testing 平均缩短测试时间 75%（最高 97%）、90% 工程团队使用 Claude Code 且日使用量增长 9 倍、80% 以上任务自动触发，一家大型企业客户分析时间从 14 小时降至 18 分钟。

### 用途

了解如何利用 CI 配置中已有的构建环境信息搭建沙箱、将流水线验证作为自动修复的信任凭证，以及用 Claude Agent SDK 和 MCP 快速集成开发工具；其中的指标可作为评估自主维护代理落地效果的参考基线。

### 证据与限制

数据来自 CircleCI 官方自述的单一客户案例，未提供独立评测或第三方验证；企业自报的效率提升幅度受其具体场景和采用方式影响，不一定适用于其他团队。

[原文](https://claude.com/customers/circleci)
