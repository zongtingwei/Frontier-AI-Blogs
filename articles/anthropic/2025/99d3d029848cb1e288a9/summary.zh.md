---
article_id: 99d3d029848cb1e288a9
source_content_hash: 4d1275154c78d23256794e5e5d5bf6ac0a9c7dd57370c3ae093ff33ff10274ff
generated_at: '2026-12-13T12:37:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4d1275154c78d2325679
source_anchor: we introduce the Anthropic AI Usage Index (AUI) to measure whether
  Claude.ai use
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:12+00:00'
  source_content_hash: 4d1275154c78d23256794e5e5d5bf6ac0a9c7dd57370c3ae093ff33ff10274ff
  reading_scope: full_text
---

# Anthropic Economic Index 报告：AI 采用的地理与企业分布不均

Anthropic 第三期经济指数报告基于对约100万条 Claude.ai 对话和一百万条第一方 API 记录的隐私保护分析，首次引入按国家（150+）和美国各州细分的地理数据及 Anthropic AI Usage Index（AUI）。结果发现：美国占总使用量21.6%，人均使用与收入强相关（人均GDP每增1%，使用量约增0.7%），以色列（AUI 7）、新加坡（4.57）领先，印度（0.27）、尼日利亚（0.2）偏低；教育类任务占比从9.3%升至12.4%，指令式自动化对话从27%升至39%。企业 API 使用中77%呈自动化模式（Claude.ai 约50%），编码占主导，且成本与使用率正相关、价格敏感度弱，复杂任务依赖更长的上下文输入。

**阅读价值：**可用于了解 AI 在全球与美国各州的早期扩散模式、企业和消费者使用 Claude 的任务构成与协作方式差异，以及企业部署中上下文数据组织这一潜在瓶颈；其开源数据可支持关于 AI 经济影响的独立研究。

**证据与限制：**数据仅来自 Anthropic 的 Claude 用户样本（2025年8月抽样），不代表整体 AI 市场；分析基于对话和转录分类而非用户级追踪，地理归属依赖 IP 定位且排除 VPN；低使用量国家/州观测少、估计不确定；企业使用仅覆盖约一半的 1P API 流量；相关性结论（如收入与使用）不构成因果证据。

[原文](https://www.anthropic.com/research/anthropic-economic-index-september-2025-report)
