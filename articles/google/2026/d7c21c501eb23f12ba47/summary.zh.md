---
article_id: d7c21c501eb23f12ba47
source_content_hash: bf0d5129421cb359506450fec7aea52c44d78cf706fcb5d7b0aaaf8aa220ded7
generated_at: '2026-11-16T12:53:33+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: bf0d5129421cb3595064
source_anchor: priced flat across its entire 1 million-token context window
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:32+00:00'
  source_content_hash: bf0d5129421cb359506450fec7aea52c44d78cf706fcb5d7b0aaaf8aa220ded7
  reading_scope: full_text
---

# Gemini 4 Hydrogen 发布：面向日常编码与智能体工作流的高速模型

博客介绍 Google 发布 Gemini 4 Hydrogen，定位为快速执行型模型，与前置的 Gemini 4 Carbon、Argon 形成互补，覆盖 AI Studio、Gemini API、Gemini 应用、Google Search 等多平台。其在 Artificial Analysis Intelligence Index 高思考档得分 51（xhigh 档 54），100 万 token 上下文全程统一定价为每百万输入 token 1.50 美元、输出 7.50 美元。相比 Gemini 3.8 Flash，默认 high 档任务完成快 2.5 倍，Terminal-Bench 4.1 得分超三倍（57% vs 18.2%），编造性陈述减少 5 倍以上。

**阅读价值：**开发者可了解 Hydrogen 在多模型工作流中的执行引擎定位（如 Antigravity 的 Orchestrator 在 Terminal-Bench 4.0 上平均省 24% 配额、快 19%）、四档思考级别的选用策略，以及各基准成绩用于模型选型对比。

**证据与限制：**各项基准数字、诚实率与抗注入能力均为 Google 自报或第三方榜单结果，具体使用限额与效果因场景而异；合作伙伴提速数据（2x-2.8x）来自早期测试，非独立验证。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen)
