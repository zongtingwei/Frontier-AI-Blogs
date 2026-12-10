---
article_id: 669c97b490d40c186243
source_content_hash: 4ac0836a7731f0d5099ba171ff03d644585a17eec759e55cec0a1e0ee88609cc
generated_at: '2026-12-10T07:53:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4ac0836a7731f0d5099b
source_anchor: median electricity use was 0.33 watt-hours per query, and median onsite
  water consumption
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-10T07:53:15+00:00'
  source_content_hash: 4ac0836a7731f0d5099ba171ff03d644585a17eec759e55cec0a1e0ee88609cc
  reading_scope: full_text
---

# OpenAI技术报告：ChatGPT与Codex单次查询的推理能耗、水耗与排放测算

报告估算了2026年7月ChatGPT与Codex每条查询的电力、水与碳排放。方法为抽样0.1%查询（含文本、图像、音频），将其追溯到处理推理请求的服务器，结合三家云服务商（Google Cloud、Azure、CoreWeave）覆盖超过27%推理容量的数据中心记录，把每月站点级IT能耗按活跃token比例分摊到各请求，再用PUE和WUE折算总能耗与直接水耗，并用逐小时电网水耗与排放因子估算间接水耗和排放。关键结果：中位数每查询总能耗0.33 Wh（其中IT能耗0.25 Wh），直接水耗0.002 mL，美国站点间接水耗0.91 mL（不计水电则为0.55 mL），排放0.15 g CO2e；均值能耗2.9 Wh，90分位2.7 Wh。2026年3月至7月，均值单查询总能耗下降27%，均值直接水耗下降49%。预训练能耗按查询数摊销，某旗舰模型截至2026年10月为2.43 Wh/查询，且随时间递减，报告建议不与推理数据直接相加。

**阅读价值：**提供了首次同时区分直接与间接水耗的行业级AI推理环境足迹测算，方法（token比例分摊能耗、PUE/WUE折算、逐小时电网因子）可复用于类似评估；结果可与Google（0.24 Wh、0.26 mL）和Microsoft（0.31 Wh）的估算对比，帮助用户和 policymaker 理解单次查询的真实资源消耗量级。

**证据与限制：**覆盖约27%推理容量，Codex查询占比偏低需加权校正；76%的水耗数据用云区域平均WUE而非站点实测，可能高估水耗；部分站点无法确认水耗为消耗性用水还是取水；未计入现场发电排放、后训练/微调能耗、硬件制造与建设等全生命周期影响；排放和水耗的间接估算仅限美国，水电蒸发的核算在总蒸发与零分配两个口径之间，真实值介于两者之间；外部审阅仅针对方法且未接触原始数据，无独立验证。

[原文](https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf)
