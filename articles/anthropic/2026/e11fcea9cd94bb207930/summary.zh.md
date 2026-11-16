---
article_id: e11fcea9cd94bb207930
source_content_hash: 68d1a976d72ea64189fe048f63d8a01fb88084c5e7eb45052848a99a3460c2b3
generated_at: '2026-11-16T06:31:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 68d1a976d72ea64189fe
source_anchor: It is state-of-the-art on nearly all tested benchmarks of AI capability
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:31:25+00:00'
  source_content_hash: 68d1a976d72ea64189fe048f63d8a01fb88084c5e7eb45052848a99a3460c2b3
  reading_scope: full_text
---

# Claude Fable 5 与 Claude Mythos 5 发布：能力、安全分类器与可信访问计划

博客介绍 Anthropic 当时发布的 Mythos 级模型 Claude Fable 5 及面向特定伙伴的 Claude Mythos 5（同一底座模型但移除部分网络安全防护）。Fable 5 配备针对网络安全、生物化学和蒸馏请求的安全分类器，被拦截时自动回退到 Claude Opus 4.8，官方称平均不到 5% 的会话触发回退；定价为每百万输入 token 10 美元、输出 50 美元。博客还报告软件工程、视觉、长上下文记忆、蛋白质设计与基因组学等基准和企业自报结果，并提出 30 天流量数据保留政策。

**阅读价值：**可用于了解该模型当时的能力定位、分类器回退机制、定价、订阅计划分阶段开放安排，以及 Mythos 5 的 Project Glasswing 与生物学可信访问计划的范围限制。

**证据与限制：**各项基准与企业评价为官方或合作方自报结果，评测细节需查 system card；药物设计、分子生物学假设与基因组学研究属早期验证，一篇假设获独立研究佐证但多数仍在实验评估中；Mythos 5 仅限受信任伙伴，博客同时宣布暂停两者访问，恢复时间未定。

[原文](https://www.anthropic.com/news/claude-fable-5-mythos-5)
