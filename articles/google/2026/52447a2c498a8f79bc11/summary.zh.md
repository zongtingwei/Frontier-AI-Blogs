---
article_id: 52447a2c498a8f79bc11
source_content_hash: 1a19f47d6b9f7e93874881256d518b1706d4ebbf00346f54a77034f7ad75f8f8
generated_at: '2026-12-16T04:06:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1a19f47d6b9f7e938748
source_anchor: WeatherNext 3 addresses these shortcomings and establishes a new state-of-the-art
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:06:37+00:00'
  source_content_hash: 1a19f47d6b9f7e93874881256d518b1706d4ebbf00346f54a77034f7ad75f8f8
  reading_scope: full_text
---

# WeatherNext 3 技术报告：利用原始观测数据提升全球天气预报的分辨率与性能

报告介绍 Google DeepMind 的全球 AI 概率集合天气预报模型 WeatherNext 3（WN3），基于 encode-process-decode 架构与 Functional Generative Networks，产出 15 天 64 成员集合预报，以 CRPS 为训练目标。相比前代 WN2，WN3 的关键改进包括：直接同化低延迟静止卫星 mosaic（SatWeave）实现每小时初始化；单层变量时空分辨率提升至 0.1° 和逐小时（含太阳辐射、云量）；训练目标扩展到卫星反演降水（PARDIG 与 IMERG）、热带气旋和稀疏站点观测，站点头可结合海拔等元数据在全球任意位置和时间预报 2 米温度与露点，对未见站点仍显著优于 WN2 与 ECMWF ENS。评测显示上层变量较 WN2 提升约 5%（约合 6 小时领先时间）；降水 PARDIG 头早期领先时间对 IMERG/MRMS/雨量计的 CRPS 分别最多降低 60%/30%/10%；2026 年 7-8 月实时评测中较 AIFS ENS v2 上层变量第一周平均提升约 10%。模型以 ERA5（1959 年起）和 HRES-fc0-5 为分析数据，经多阶段课程训练至 0.1°，并通过 epistemic dropout 维持集合离散度。

**阅读价值：**了解当前最先进 AI 全球集合预报模型的具体架构、多模态数据融合方式、训练课程与评测协议；其小时初始化、站点连续查询输出和直接观测训练思路可为气象 AI 建模、降水与台风预报评估、以及后处理一体化设计提供参考；报告对伪站点填充、输入 dropout、输出裁剪等工程细节的记录对复现类似系统有直接参考价值。

**证据与限制：**主要评测基于 HRES-fc0 等分析场作为真值，与 WN3 训练数据同源，非完全独立；IMERG 既是目标也是部分评测真值；2026 年 7-8 月实时评测仅 6 周，样本量小，作者提示不宜过度解读。极端降水（超过 4 mm/6h）未评测。模型存在六边形网格伪影和 6 小时步边界的时间不连续，单成员样本可见，尽管中位数等统计量基本无伪影；气旋强度和范围预报较 WN2 更欠离散（under-spread），作者归因于更大模型可能对气旋变量过拟合。南极地区站点头因缺观测数据约束不足；PARDIG 训练中存在 0.1° 网格对齐 bug 导致部分区域偏差。WN3 为实验性系统，报告声明其预报不构成官方灾害预警。

[原文](https://arxiv.org/pdf/2609.03582)
