---
article_id: b5a8b17a0e7a4c249bf8
source_content_hash: ac4d25b5acb9360601f0ae3076b703f9f2a5ad397faafeada02f5a1715ffd06f
generated_at: '2026-11-16T15:44:47+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ac4d25b5acb9360601f0
source_anchor: we first generate a set of anonymized metrics from the data of Google
  users who opted in to Location History
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:46+00:00'
  source_content_hash: ac4d25b5acb9360601f0ae3076b703f9f2a5ad397faafeada02f5a1715ffd06f
  reading_scope: full_text
---

# Google COVID-19 社区流动性报告匿名化处理技术报告（1.1版）

报告介绍2020年4月2日发布的 Google COVID-19 Community Mobility Reports 的聚合与匿名化流程，数据来自自愿开启 Location History（默认关闭）的 Google 用户。方法：对每日各地理层级（国家、一级行政区、县级，对应粒度0/1/2）统计各类场所（零售娱乐、食品杂货药店、交通、公园、住宅、工作场所）的唯一访客数，用开源差分隐私库添加拉普拉斯噪声，并限制每用户每日最多贡献4个〈类别,地点〉对；住宅指标采用差分隐私有界均值机制，工作场所指标统计停留超过1小时的用户数。基线取2020-01-03至02-06固定5周内同星期的中位数，发布每日相对基线的百分比变化；区域小于3km²或去噪后贡献用户数小于100的指标被剔除，百分比变化可能有超过±10个百分点的5%错误风险时以星号标注不发布。整个流程为ε-差分隐私（δ=0），每类指标预算约ε=0.44，报告通过分组缩放因子在不重算基线的情况下平滑算法更新带来的数值偏移。

**阅读价值：**了解大规模位置趋势数据发布中差分隐私的具体工程实现：噪声参数表、每用户贡献上限、置信区间过滤规则与隐私预算分配，可为此类聚合统计的隐私保护设计提供参考。

**证据与限制：**指标基于开启 Location History 的 Google 用户子集，不代表全人群；报告仅显示相对基线的百分比变化趋势，聚合数据不能直接推断个体行为或因果效应；后续算法更新会引入数值偏移，基线期间数据未用新逻辑重算。

[原文](https://arxiv.org/pdf/2004.04145)
