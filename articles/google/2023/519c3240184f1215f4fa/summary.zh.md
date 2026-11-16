---
article_id: 519c3240184f1215f4fa
source_content_hash: 3d563cb275cbcce66cc6f6351a7b8d6034d3effb9fb716e4a75e13d012a31f2d
generated_at: '2026-11-16T13:05:21+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 3d563cb275cbcce66cc6
source_anchor: 我們把 Gemini 設計成原生就是多模態的模型，一開始就在不同的模態上進行預先的訓練
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:05:21+00:00'
  source_content_hash: 3d563cb275cbcce66cc6f6351a7b8d6034d3effb9fb716e4a75e13d012a31f2d
  reading_scope: full_text
---

# Gemini 1.0：Google 的多模态模型系列

博客介绍 Gemini 1.0 是 Google 当时最强、最通用的模型系列，包含面向复杂任务的 Ultra、适合扩展任务的 Pro，以及适合装置端任务的 Nano。文章称 Gemini 原生支持文字、图像、音讯、视频和程式码，并报告 Ultra 在 32 项学术基准中的 30 项超过当时先进基准，MMLU 得分为 90.04%；同时介绍 AlphaCode 2、TPU 基础设施、安全评估及产品和 API 发布计划。

**阅读价值：**可用于区分 Gemini 各尺寸模型的设计目标，理解 Google 当时对多模态训练、基准评测、程式码生成、部署基础设施和安全措施的官方说明。

**证据与限制：**性能、MMLU、MMMU、AlphaCode 2 和搜索延迟等数字均为 Google 自报结果，博客未完整呈现测试配置、对照系统和统计不确定性。Ultra 当时仍在信任与安全检查中，部分功能属于计划或实验阶段。

[原文](https://blog.google/intl/zh-tw/products/explore-get-answers/2023_12_google-gemini)
