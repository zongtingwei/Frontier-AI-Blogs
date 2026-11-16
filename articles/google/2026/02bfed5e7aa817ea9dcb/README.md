# Gemini Decisions API：快速、校准良好的多模态封闭决策

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-11

博客介绍新的 Gemini Decisions API，由 Gemini Decision 1 模型（gemini-decision-1）驱动，用于工具选择、策略检查、模型路由等封闭式决策。单次前向传播对候选选项打分而非逐 token 生成文本，支持文本、图像、音频、视频、PDF（最高256K token）的共享输入和最多1,000个独立问题，端到端延迟150-250毫秒，输入价格0.10美元/百万 token 且不收输出 token 费。提供三种题型：noul（是/否）、choice（2-255选项）、score（有序评分量表），每个答案附0到1的置信分。

### 用途

开发者可用该 API 构建低延迟控制面，如意图路由、多模态审核检查和量表评分，无需训练自定义分类器；文档含 Python/JavaScript/REST 指南和示例应用，支持多个生态集成。

### 证据与限制

官方报告称在共享基准套件上比配合 Interactions API 使用的 Gemini 3.5 Flash-Lite 便宜近5倍，该对比仅限此基准范围；延迟数据为模型中位数计算50-100毫秒、上下文最高16K token，更大上下文的表现未说明。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api)
