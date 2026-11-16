---
article_id: 1972a6107d7cc016e042
source_content_hash: 241fd75728994229be92f3f43a5bb50229890bd1b14aef594ae41ab9c44696ec
generated_at: '2026-11-16T07:17:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 241fd75728994229be92
source_anchor: a highly accurate global precipitation map at 15-minute temporal resolution
  and roughly 10-kilometer resolution
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:17:02+00:00'
  source_content_hash: 241fd75728994229be92f3f43a5bb50229890bd1b14aef594ae41ab9c44696ec
  reading_scope: full_text
---

# DeepMind 开放 AI 天气模型背后的 SatWeave 与 PARDIG 数据集

博客介绍 Google DeepMind 发布 SatWeave 和 PARDIG 两个数据集，均用于其当时发布的 WeatherNext 3 模型。SatWeave 将多颗地球静止卫星影像整合为 17 通道的全球马赛克，每小时更新一次，并提供超过十年的历史存档与实时数据；PARDIG 是基于 AI 的全球降水再分析数据集，以 NASA GPM 星载雷达稀疏观测为训练目标，用 SatWeave 影像和 ECMWF 大气场作输入，输出 15 分钟、约 10 公里分辨率的降水图。博客报告 PARDIG 在美国、欧洲和日本雷达网络及超过 36,000 个气象站的评估中优于 IMERG-Final，对轻中强度降水的逐小时检测技巧提升超过 30%。

**阅读价值：**可用于天气、水文与气候相关的建模和下游应用开发：SatWeave 的小时级全球影像可用于太阳能发电和野火监测等预测研究，PARDIG 的实时数据与 1999 至 2026 年历史存档可用于洪水、滑坡和干旱建模，尤其适用于缺乏地面雷达覆盖的地区。数据集已在 Google Cloud Storage 开放，PARDIG 历史目录也可在 Google Earth Engine 中获取。

**证据与限制：**评测结论基于博客自报的对地面雷达网络和气象站的对比评估，属企业自报结果；PARDIG 分辨率约 10 公里、平均延迟约五小时，不等于地面雷达精度；其宣称的全球可靠性为预期判断，而非逐区域实测验证。

[原文](https://deepmind.google/blog/opening-the-datasets-behind-our-ai-weather-models)
