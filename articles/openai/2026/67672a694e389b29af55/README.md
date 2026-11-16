# Amplitude 如何借助 OpenAI 模型用 Wave 在 1–2 天内上线产品改进

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-12

博客介绍 Amplitude 的主动式产品代理 Wave，约 80% 基于 OpenAI 模型（含 GPT-6.1 Sol、GPT-6 Luna 和 GPT-Image-2.5 Flare），通过分析会话回放、数据和代码发现改进机会，生成技术方案后交由 Codex 等编码代理实现并度量效果。官网首页案例中，Wave 发现用户绕过通用建议卡片，改为基于近期活动个性化后，一天内卡片发送量相对对照组提升 160%。Amplitude 称各任务评估显示 GPT-6.1 Sol 在调查类评测中得 4.06/5 分，发行改进时间估计从约一个月缩短到 1–2 天。

### 用途

展示多模型分工（推理、低成本扫描、图像 mockup）的代理工作流设计，以及机会发现到编码代理交接加 A/B 验证的完整流程，可作产品代理架构与模型选型评估方法的参考。

### 证据与限制

数据来自 Amplitude 自报的内部评估和自家首页单一案例，客户侧统计由里程碑插值而来且注明为示意曲线；Wave 当时处于 beta，160% 提升等结果不保证推广到其他场景。

[原文](https://openai.com/business/customer-stories/amplitude)
