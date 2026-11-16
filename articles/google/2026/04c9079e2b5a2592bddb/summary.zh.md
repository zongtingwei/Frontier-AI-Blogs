---
article_id: 04c9079e2b5a2592bddb
source_content_hash: 4116009789d9ed1faf87985f836a322f68fd692944fd20cb93dd4e500f4f91fa
generated_at: '2026-11-16T15:42:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4116009789d9ed1faf87
source_anchor: shows that PARDIG consistently outperforms IMERG V07 (Final and Early),
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:15+00:00'
  source_content_hash: 4116009789d9ed1faf87985f836a322f68fd692944fd20cb93dd4e500f4f91fa
  reading_scope: full_text
---

# PARDIG技术报告：基于稀疏星载雷达观测的全球降水估计

报告介绍PARDIG框架：基于球面图-网格transformer（graph-mesh transformer），以ECMWF HRES大气状态分析和静止卫星多光谱图像（SatWeave，11通道、30分钟）为稠密输入，训练预测GPM卫星CORRA双频雷达的稀疏高质量降水率观测，训练时不使用任何地面雷达或雨量计数据。模型采用连续坐标查询输出头预测14个降水强度分档的概率分布，经校准超越概率阈值转为确定性雨率。PARDIG-NRT以0.1°空间、15分钟时间分辨率输出2016年至今的全球降水场，端到端延迟约2-8小时；PARDIG-LR变体使用ERA5、GridSat-B1和被动微波辐射计将记录回溯至1999年，2008年后年际均值稳定，2008年前因卫星观测稀疏存在分布偏移。评测以美国MRMS、欧洲EURADCLIM、日本JMA Radar-AMeDAS三个独立雷达网和36,678个地面站为基准，报告称PARDIG在所有雨率阈值上CSI均优于IMERG V07、MSWEP V3、ERA5和HRES，改进在强降水处最大（CONUS 25 mm/h时CSI 0.12对基线≤0.03），1 mm/h下在全球89.9%站点超过IMERG Final；2024-2025年留存测试年雷达评测无性能退化。用PARDIG作为训练目标的WeatherNext 3降水预报6小时CRPS比IMERG头约低15%。

**阅读价值：**读者可据此了解稀疏星载雷达监督加稠密多模态输入的降水反演范式及其实测表现；PARDIG-NRT与PARDIG-LR数据集以CC BY 4.0许可在Google Cloud Storage和Earth Engine开放发布，可用于水文模拟、极端降水分析和作为天气模型训练目标。

**证据与限制：**评测仅限有独立地面观测的区域；部分中纬度高海拔山区站点表现劣于IMERG Final，欧洲阿尔卑斯冬季降水被低估（或与GPM对轻雪、毛毛雨敏感性不足有关）；GPM轨道覆盖止于约67°N/S，极地依赖无约束外推；PARDIG-LR在2008年前有系统性低估；系统为实验性AI产品，报告明确不用于官方灾害预警。

[原文](https://arxiv.org/pdf/2611.13941)
