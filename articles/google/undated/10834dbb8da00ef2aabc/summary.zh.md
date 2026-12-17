---
article_id: 10834dbb8da00ef2aabc
source_content_hash: 1bdf0cb74f490708d2403a17940f7d659cdaca59d02aa71cd5484b6ebf0bf379
generated_at: '2026-12-17T05:51:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1bdf0cb74f490708d240
source_anchor: the embedding-based approaches improved upon baseline geostatistical
  methods in 13 of 15 (87%) indicators tested
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:51:20+00:00'
  source_content_hash: 1bdf0cb74f490708d2403a17940f7d659cdaca59d02aa71cd5484b6ebf0bf379
  reading_scope: full_text
---

# 地理空间基础模型嵌入预测马拉维卫生机构项目指标的评估报告

报告评估三种GeoFM嵌入来源（Google PDFM、Google AlphaEarth卫星嵌入、手机通话详单记录CDR）在马拉维552个卫生集水区预测15项常规卫生指标的表现，预测目标来自DHIS2和LIMS（2021年1月至2023年5月），使用XGBoost模型并以IDW和普通克里金插值为基线，采用80/20训练测试划分及5折交叉验证。结果显示，嵌入方法在15项指标中的13项（87%）优于基线地理统计方法，但性能因指标差异较大；整合三种嵌入的Multi-GeoFM模型整体最稳健，人口密度交叉验证R²为0.63、测试集R²为0.64，新增HIV病例测试集R²为0.68，儿童疫苗接种测试集R²为0.55。基线方法平均交叉验证R²仅约0.09，而对结核病和营养不良等底层数据较少的指标，所有方法R²都接近零。

**阅读价值：**为低资源环境下用GeoFM嵌入补充常规卫生信息系统提供实证参考：可用于选择嵌入来源（计数型指标宜用PDFM、人口密度和疟疾可用卫星嵌入）、评估多源嵌入整合策略，以及识别哪些指标（如结核病、营养不良）仍依赖原始数据收集改善。

**证据与限制：**研究仅限马拉维，未必能推广到其他中低收入国家；预测目标依赖DHIS2和LIMS常规上报，数据完整性和准确性参差；剔除高缺失或高零值机构可能引入偏倚；部分指标（STI、儿童接种、营养不良）缺乏合适人口分母无法计算率；结果为横断面预测性能，不构成因果关系或疗效证据，低数据量指标上的结论参考价值有限。

[原文](https://arxiv.org/pdf/2510.25954)
