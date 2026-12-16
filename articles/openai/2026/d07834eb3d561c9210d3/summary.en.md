---
article_id: d07834eb3d561c9210d3
source_content_hash: 5d2509521d833e4ef5726a3ad1d103336565e110fc8aefec691036468494713b
source_summary_hash: 64fc088e157b08198558604b7a7daeb67d7d14392a46141a222185604eb2e3e9
generated_at: '2026-12-16T03:46:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: based on real requests and records from the data centers that handled
  them
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:18+00:00'
  input_hash: e1cf8ce125eec15de9eac9a2089225763da7b0ebd5ba3c947f25603062866bef
---

# How much water and electricity does AI use?

OpenAI estimates the per-query resource consumption of ChatGPT and Codex based on real request data from July 2026: median electricity use of 0.33 Wh (average 2.9 Wh) and median data center water use of 0.002 mL (average 0.97 mL). Power-generation water use and emissions are counted only for US sites. The report distinguishes medians, averages, and 90th percentiles, explains why studies differ in scope (direct water use vs. indirect power-generation water), and notes that average electricity use fell 27% and average data center water use fell 49% between March and July.

## Practical use

Offers first-hand, company-reported data on AI inference resource consumption, useful for comparing against earlier public estimates (such as a bottle of water per email) and for understanding how statistical scope, cooling methods, and query complexity affect results.

## Evidence and limitations

The data are a one-month snapshot covering only about a quarter of inference capacity; power-generation water and emissions cover US sites only, with emissions computed per local grid and excluding clean energy procurement. Training, API traffic, data center construction, and chip manufacturing are not included, nor are impacts on specific communities.

[Source](https://openai.com/index/how-much-water-and-electricity-does-ai-use)
