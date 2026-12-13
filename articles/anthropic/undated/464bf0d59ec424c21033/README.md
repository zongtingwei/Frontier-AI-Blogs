# Warp 基于 Claude 重构终端的智能体开发环境案例

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

博客介绍 Warp 将终端演进为智能体开发环境，默认在编码任务中使用 Claude 模型，并推出云编排平台 Oz，支持从终端、Slack、Linear、GitHub 或 API/SDK 启动和操控 Claude Code 与 Warp Agent。官方报告其服务 80 万月度开发者，累计运行 1000 万次 Claude Code 会话（每周超 40 万次），Warp Agent 已记录 4000 万次对话，其中 65% 的 token 路由到 Claude，平台每日处理 550 亿 Claude token。团队称 Claude Sonnet 4 使智能体从“浅而广”的任务升级到可承担完整开发生命周期工作。

### 用途

了解企业如何基于 Claude 构建智能体编排平台的具体架构与用法：本地与云端运行 Claude Code、多智能体并行、代码评审集成及模型选择策略，可参考其团队协作与自托管部署方案。

### 证据与限制

数据为 Warp 自报且为撰写时快照，使用规模与体验描述来自官方案例，未经独立验证；引用的用户评价为个案，不代表所有场景效果。

[原文](https://claude.com/customers/warp)
