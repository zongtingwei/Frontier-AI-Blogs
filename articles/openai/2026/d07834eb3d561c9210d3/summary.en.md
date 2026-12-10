---
article_id: d07834eb3d561c9210d3
source_content_hash: 5d2509521d833e4ef5726a3ad1d103336565e110fc8aefec691036468494713b
source_summary_hash: d4a495528ea8d58c599c3b266b4705c95ecd048f533e0b629debbf4be460ec4b
generated_at: '2026-12-10T07:40:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: based on real requests and records from the data centers that handled
  them
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-10T07:41:43+00:00'
  input_hash: c1268cb903734d0b2bb682adccaa50a0a99a2c202e3d4b2b51543f5c84495613
---

# How much water and electricity does AI use?

Based on July 2026 data center records of real ChatGPT and Codex requests, OpenAI estimates per-query resource use: median electricity of 0.33 Wh, median data center water use of 0.002 mL, median US grid water use of 0.91 mL, and median emissions of 0.15 g CO2e. Means are far higher than medians because a small number of long tasks (e.g., drug candidate screening) consume much more power. From March to July, average per-query electricity fell 27% and data center water use fell 49%, mainly due to software improvements.

## Practical use

Useful for understanding the magnitude of AI inference resource consumption, why different studies diverge (direct vs. indirect water accounting), and why means differ from medians due to workload distribution; suitable for comparison with earlier estimates like 'a bottle of water' or 'five drops'.

## Evidence and limitations

Data covers only about a quarter of inference capacity as a single-month snapshot; grid water and emissions cover US sites only and use local grid factors, excluding clean energy procurement (which would cut Google-site emissions by 89% per the report). Training, API traffic, data center construction and chip manufacturing are excluded, local community impacts are not reflected, and the figures are company-reported.

[Source](https://openai.com/index/how-much-water-and-electricity-does-ai-use)
