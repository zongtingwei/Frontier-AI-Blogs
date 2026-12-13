# Rocket.new 基于 Claude 模型家族从单条提示生成网站

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

Rocket.new 通过单条自然语言提示生成含表单、导航和设计决策的多页网站。其七层决策架构按任务分流 Claude 模型：Opus 4.6 负责站点架构与用户流的深度研究，Sonnet 4.5 负责生成 HTML/CSS/JavaScript 代码，Haiku 4.5 处理速度和成本敏感的轻量任务。团队称曾通过数百次实验调整系统提示与上下文，使 Sonnet 4.5 在无需迭代的情况下产出动画与媒体丰富的新式设计。

### 用途

展示多模型路由与内部分评工具的工程实践，可参考其如何在不同 Claude 模型间按质量、成本和速度分配任务，以及如何在不更换模型的前提下提升生成式设计质量。

### 证据与限制

为企业自述案例（Anthropic 官方发布），成本与时间对比（约 $200、15 分钟对比传统代理约 $20,000、一个月）及用户数量等数字来自 Rocket 自报，未经独立验证；设计质量评价属主观判断；网站改版功能与 Agent SDK 实验尚处早期阶段。

[原文](https://claude.com/customers/rocket)
