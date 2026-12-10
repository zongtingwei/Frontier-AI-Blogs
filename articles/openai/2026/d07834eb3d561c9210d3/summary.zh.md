---
article_id: d07834eb3d561c9210d3
source_content_hash: 5d2509521d833e4ef5726a3ad1d103336565e110fc8aefec691036468494713b
generated_at: '2026-12-10T07:40:19+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5d2509521d833e4ef572
source_anchor: based on real requests and records from the data centers that handled
  them
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-10T07:40:19+00:00'
  source_content_hash: 5d2509521d833e4ef5726a3ad1d103336565e110fc8aefec691036468494713b
  reading_scope: full_text
---

# OpenAI 报告：一次 AI 查询消耗多少水和电

博客介绍 OpenAI 基于 2026 年 7 月 ChatGPT 与 Codex 真实请求的数据中心记录，估算单次查询的资源消耗。中位数电耗 0.33 瓦时、数据中心耗水 0.002 毫升，美国站点发电耗水中位数 0.91 毫升、排放中位数 0.15 克 CO₂e；平均值远高于中位数，因为少量长任务（如药物候选筛选）耗电更多。3 月至 7 月平均每查询电耗下降 27%、数据中心耗水下降 49%，主要来自软件改进。

**阅读价值：**可用于了解 AI 推理资源消耗的量级、为何不同研究数字差异巨大（直接与间接用水口径不同），以及平均值与中位数差异背后的负载分布；适合对比早前“一瓶水”“五滴水”等估算。

**证据与限制：**数据仅覆盖约四分之一推理容量，为单月快照；电网耗水与排放仅限美国站点；排放按当地电网计算，未计入清洁能源采购（计入后 Google 站点排放可降 89%）；未含训练、API 流量、数据中心建造与芯片制造；也未反映单一数据中心对当地社区的影响。数据为厂商自报。

[原文](https://openai.com/index/how-much-water-and-electricity-does-ai-use)
