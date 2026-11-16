---
article_id: f0dc85dcc6d3444f6482
source_content_hash: ce258c7baf257ae23e164f62316c29808161ef4c700b395e358cef86796beda7
generated_at: '2026-11-16T11:07:26+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ce258c7baf257ae23e16
source_anchor: keeps external evaluations confined to a cryptographic “box” where
  they can’t be used by models later
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:26+00:00'
  source_content_hash: ce258c7baf257ae23e164f62316c29808161ef4c700b395e358cef86796beda7
  reading_scope: full_text
---

# 全球首次对专有前沿模型进行双盲 AI 评测

Google DeepMind 介绍了据称是全球首次对专有前沿级 AI 模型的双盲评测：与新加坡 AI 安全研究院、OpenMined、AVERI 和 MLCommons 合作，在 Google Cloud 机密计算（Confidential Space）的密码学隔离环境中，用一个 Gemini Flash Lite 模型对机密基准进行测试。评测者无法查看模型权重，Google 也无法查看评测方的测试提示词，从而防止基准污染、避免以往“交出提示词或交出权重”的两难。

**阅读价值：**模型评测与 AI 治理工作者可了解用机密计算实现双盲外部评测的具体方法，为独立机构在不泄露数据主权或知识产权的前提下测试模型提供参考方案。

**证据与限制：**这是试点项目，被测对象仅为一个 Gemini Flash Lite 模型；博客未在正文给出具体评测分数，方法与结果需参考其技术报告，结论不代表对所有模型的普适验证。

[原文](https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations)
