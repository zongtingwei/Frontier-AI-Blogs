# JioStar 首席架构师谈 5 亿用户规模的 AI 内容发现

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-11

OpenAI Executive Function 系列访谈，JioStar 首席架构师 Vijay Seshadri 介绍用 OpenAI API 在 JioHotstar 内构建语音-视觉对话助手，支持找影视、比赛片段和板球统计，覆盖 15 种语言、约八周上线，服务超 5 亿用户，最多 72.5 百万并发观赛。团队以准确率、延迟、成本三方权衡设计，采用 maker-checker 模式（LLM as judge 验证器）、先定护栏再建评测，并用领域专家构建种子数据集，Codex 用于加速生成评测用例。

### 用途

为将 AI 应用从演示推向生产提供工程参考：如何划定系统不回答的范围、用反馈回路持续扩充评测、监控生产中的模型效果而非仅看 P99 延迟，以及高管应关注结果指标而非代码行数等输入指标。

### 证据与限制

内容为受访者自述经验与观点，属 Execut­ive Summit 访谈，无第三方验证；平台规模、用户占比（超 60% 用语音）等数字均为 JioStar 自报；经验基于其特定业务场景，未必适用于其他企业。

[原文](https://openai.com/index/jiostar-vijay-seshadri)
