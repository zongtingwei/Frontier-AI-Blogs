---
article_id: 5685e97eef09b169923c
source_content_hash: 3a0966b6a90dffa8b6de969a26601d523733dd71d8059a2c559c194c01af4065
generated_at: '2026-12-23T01:39:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3a0966b6a90dffa8b6de
source_anchor: 'We’re launching Opus 5.6 and Sonnet 5.6: two much more intelligent
  models for coding, analysis, and design'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:32+00:00'
  source_content_hash: 3a0966b6a90dffa8b6de969a26601d523733dd71d8059a2c559c194c01af4065
  reading_scope: full_text
---

# Claude Opus 5.6 与 Sonnet 5.6 发布公告：能力提升、基准成绩与安全防护

博客介绍 Anthropic 发布 Claude Opus 5.6 和 Sonnet 5.6 两款模型，价格与各自前代相同。Opus 5.6 在视觉与空间感知、编程、科学研究等方面较 Opus 5.5 明显提升，例如 FrontierCode 2.0 得分 57.6% 对 47.3%；Sonnet 5.6 成为 Free 计划默认模型，并在审计 540 页文档时找出 94% 的植入错误（Sonnet 5.5 为 65%）。安全方面，Opus 5.6 被认定在无防护时达到生物能力阈值 CB-2，其上启用了生物、网络安全、密码学及 LLM 预训练研究的分类器并会将请求重定向至旧模型；Sonnet 5.6 未达 CB-2 阈值，无 LLM 预训练研究分类器，网络安全分类器与此前 Opus 5.5/Sonnet 5.5 相同，生物防护则是首次应用于 Sonnet 系列模型。

**阅读价值：**可了解两款新模型在编程、视觉、法律、医疗等基准上的具体得分与前代及竞品对比、API 定价与 Fast mode 等功能，以及生物、密码学和 LLM 预训练研究等领域会被拦截或重定向的适用限制，便于开发者选择模型并规避误触发。

**证据与限制：**基准成绩来自官方自报及内部评测（如 CVE Rediscovery 在关闭安全防护下运行，RoboDojo Sim 为官方自测）；早期测试者反馈为企业自报结果，无法独立验证；安全分类器较保守，可能误拦正常请求，官方表示将随误报减少逐步收窄防护范围。

[原文](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
