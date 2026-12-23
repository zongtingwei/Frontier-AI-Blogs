---
article_id: 485b3725f878d0a2ea3e
source_content_hash: 7a2d9c8044b9c3ba1b7e39987e75ede6ee028ee2131f7653b733bdf6a61bd9e2
generated_at: '2026-12-23T01:38:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7a2d9c8044b9c3ba1b7e
source_anchor: GPT‑6.3 Astra scored 50.9% on average, compared with 46.8% for Claude
  Fable 5.2
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:38:57+00:00'
  source_content_hash: 7a2d9c8044b9c3ba1b7e39987e75ede6ee028ee2131f7653b733bdf6a61bd9e2
  reading_scope: full_text
---

# ChatGPT for Financial Services 更新：接入 GPT‑6.3 Astra、新金融搜索与数据集

博客介绍 ChatGPT for Financial Services 的更新：基于 GPT‑6.3 Astra 强化金融推理与判断，并新建金融搜索索引，让模型在检索前先处理和摘要文档，更好地定位财报脚注等信息。新功能包括 Company Screeners 筛选公司、Email with ChatGPT 对比条款书、Excel/Word/PowerPoint 插件联动、Earnings Calls 定位录音片段，并新增 LSEG I/B/E/S 一致预期与 Grata Intelligence 私募公司数据。在 56 项内部投行任务评测中，GPT‑6.3 Astra 平均得分 50.9%，高于 Claude Fable 5.2 的 46.8%，且单任务成本低约 70%。

**阅读价值：**金融机构（银行、资产管理公司与投资公司）可了解如何用筛选工具建立标的清单、用一致预期核对业绩差异、用录音回放核验管理层表述，以及通过管理员控制、数据驻留和 Amazon Bedrock/Azure/Google Cloud 接入来配置企业级安全。

**证据与限制：**56 项内部投行任务评测为官方自报结果，由模型获得完成任务所需的全部信息；搜索索引改进基于 FrontierFinance 和 Vals AI Finance Agent v2.1 两个外部基准，在所测的五个推理努力级别上得分更高，但未给出具体数值。新数据集与集成可用性以原文当时表述为准。

[原文](https://openai.com/index/chatgpt-financial-services-updates)
