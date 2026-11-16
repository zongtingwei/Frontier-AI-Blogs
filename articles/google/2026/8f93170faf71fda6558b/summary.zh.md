---
article_id: 8f93170faf71fda6558b
source_content_hash: 316eb8a46439625194aafb6604200ead89cafae1a7f3f606d8c5d824838314e0
generated_at: '2026-11-16T07:26:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 316eb8a46439625194aa
source_anchor: ForTy picked the right forest type 90% of the time, and told forest
  apart from non-forest land 95% of the time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:26:47+00:00'
  source_content_hash: 316eb8a46439625194aafb6604200ead89cafae1a7f3f606d8c5d824838314e0
  reading_scope: full_text
---

# ForTy 2020：10米分辨率全球森林类型地图及2017-2025变化时间序列

博客介绍 Google DeepMind、Google Research 与 WRI、IIASA 合作发布的 ForTy 2020 地图，将全球每块10米土地按 FAO 定义分为原生林、自然再生林、人工种植林、 plantation 林、经济作物/农林混作和其他土地六类。模型基于约170万个专家标注点位和 AlphaEarth Foundations 卫星嵌入数据训练，经9000多处随机站点验证，森林类型分类准确率90%，森林与非森林区分准确率95%，并随附2017至2025年逐年变化时间序列，可显示自然林被种植园或农田替代等隐藏转变。

**阅读价值：**可用于支撑欧盟零毁林法规（EUDR）合规评估、供应链毁林风险审查、保护资金投向判断和森林变化研究；地图和时间序列在 Google Earth Engine 上以开放许可免费获取，且提供各类别概率分数以便用户按地区和精度需求调整阈值。

**证据与限制：**分类准确率为官方验证报告结果；类别部分依赖土地用途而非外观，模型在困难区域靠针对性复查补充标注，可能仍有局部误差；时间序列为早期版本，官方表示仍将持续改进，用户应结合高分辨率影像核查关键地块。

[原文](https://deepmind.google/blog/beyond-tree-cover-mapping-the-worlds-forest-types)
