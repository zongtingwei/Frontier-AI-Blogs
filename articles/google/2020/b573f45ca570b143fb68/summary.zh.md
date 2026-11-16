---
article_id: b573f45ca570b143fb68
source_content_hash: 61cde62a718e9f93a894430b98c6cbc61184579bdbda6d8f82bb14e641a43311
generated_at: '2026-11-16T15:44:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 61cde62a718e9f93a894
source_anchor: "protect the daily symptom search activity of every user with ε-differential\
  \ privacy\n                                             for ε = 1.68"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:23+00:00'
  source_content_hash: 61cde62a718e9f93a894430b98c6cbc61184579bdbda6d8f82bb14e641a43311
  reading_scope: full_text
---

# Google COVID-19搜索趋势症状数据集匿名化流程技术报告（1.0版）

报告介绍Google COVID-19 Search Trends症状数据集的聚合与匿名化流程：该公开数据集按地区发布约400种症状（如咳嗽、发烧、呼吸困难）搜索量的相对趋势，时间粒度为每日或每周，地理粒度分国家、一级行政区、二级行政区三个层级。匿名化通过Laplace噪声实现差分隐私，保护每用户每日症状搜索活动，总ε=1.68，其中97.5%（1.638）用于症状搜索计数，2.5%（0.042）用于归一化计数。用户贡献受限于每个症状最多一次、每天总计不超过三个计数，超出部分被丢弃；报告称约75%用户每天搜索不超过三个症状，故丢弃数据较少。发布时按归一化计数缩放至0-100，并丢弃噪声导致不可靠的指标（保留条件为有50%以上概率落在原值25%范围内）；日/周粒度决策基于匿名化数据，对同一症状和地区只消费一份隐私预算。

**阅读价值：**帮助数据使用者在利用该数据集分析症状搜索趋势时，理解其隐私保护机制、噪声参数、贡献限制及不可靠数据过滤与粒度选择规则，从而正确解读数据质量与覆盖率；报告中的匿名化设计（分层隐私预算、贡献约束、基于后处理属性的无预算筛选）也可作为差分隐私数据发布的工程参考。

**证据与限制：**报告针对2020年9月发布的初始版本数据集，描述的是当时的匿名化流程；数据反映搜索量而非实际发病率，噪声和小样本地区会造成偏差或数据缺失；差分隐私保证的是隐私保护强度，不代表数据的流行病学有效性。

[原文](https://arxiv.org/pdf/2009.01265)
