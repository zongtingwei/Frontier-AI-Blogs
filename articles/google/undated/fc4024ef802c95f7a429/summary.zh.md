---
article_id: fc4024ef802c95f7a429
source_content_hash: c6779430e6e8e6cecafb9303ce6c85ea4361dea11f3ebb362e96bb84f95c7e36
generated_at: '2026-11-16T15:47:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c6779430e6e8e6cecafb
source_anchor: covering flood-prone regions around rivers with a total area of 287,000
  km2
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:10+00:00'
  source_content_hash: c6779430e6e8e6cecafb9303ce6c85ea4361dea11f3ebb362e96bb84f95c7e36
  reading_scope: full_text
---

# Google机器学习洪水预报系统运营技术报告

报告介绍Google端到端实时洪水预警系统，面向大型有水文站的河流，包含数据校验、水位预报、淹没建模和警报分发四个子系统。水位预报使用Linear回归和LSTM网络（含hindcast/forecast双LSTM结构，权重跨站共享，采用CMAL分布估计不确定性），淹没建模使用Thresholding模型（仅预报淹没范围）和首次提出的Manifold模型（基于DEM同时计算范围和深度），并用基于St. Venant方程的Hydraulic模型作对照。2021年季风季系统在印度和孟加拉国覆盖376个目标水文站、287,000 km2易涝区域，水位预报应用于167个站，淹没模型应用于233个站，以16x16 m2分辨率制图。评估显示LSTM显著优于Linear（Persistent-NSE中位数0.67对0.60）；Thresholding优于Hydraulic模型（11个AOI平均F1 75.08%对70.47%）且计算和人工成本低；Thresholding与Manifold的F1中位数在交叉验证和leave-extreme-out下约为69%和76%。季风季发送约115M条通知，触达约2,200万人，警报通过Google搜索、推送通知和地图以九种本地语言发布。

**阅读价值：**为运营洪水预警系统的设计与评估提供罕见公开案例：可了解ML水位预报与淹没制图的实际架构（状态传递双LSTM、像素级阈值学习、Laplace插值水面高度）、训练数据规模与指标（NSE、Persistent-NSE、F1、leave-extreme-out验证），以及ML模型相对物理水力模型在精度与部署成本上的量化对比，可用于同类运营系统的基准参考。

**证据与限制：**系统仅针对大型有水文站河流，依赖6-7年历史水位数据和上游测站，不适用于无站流域、中小流域（<1,000 km2）和山洪。淹没深度缺乏真值数据，Manifold模型仅在淹没范围上训练验证，深度精度未大规模检验。各指标为印度和孟加拉国特定流域的历史评估结果，与其他系统对比（如美国NWS）流域不同、不完全可比。代码专有，水位数据为政府财产不可分发。

[原文](https://arxiv.org/pdf/2111.02780)
