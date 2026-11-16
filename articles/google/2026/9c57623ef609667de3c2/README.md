# Gemini API 托管智能体新增 3.6 Flash 默认模型、环境钩子与预算控制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-28

博客介绍 Gemini API 托管智能体的更新：antigravity-preview-05-2026 智能体默认运行 Gemini 3.6 Flash，可用 agent_config.model 显式选择 3.5 Flash-Lite 等模型；环境钩子（environment hooks）通过 .agents/hooks.json 在每次工具调用前后运行自定义脚本，支持正则匹配、拒绝调用和 HTTP 处理器；此外还有免费层访问、max_total_tokens 预算控制（达到上限返回 incomplete 且可继续）、定时触发的 cron 调度，以及可列出和删除沙箱会话的 Environments API。

### 用途

开发者可为智能体工具调用加入安全门禁和自动格式化脚本，控制多轮自主任务的 token 消耗，用触发器自动化周期任务并主动清理沙箱。

### 证据与限制

模型与定价信息为博客发布时的官方报告；客户案例（OffDeal）为自述用法，效果未经独立验证。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/expanding-managed-agents-gemini-api-3-6-flash-hooks)
