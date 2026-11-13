---
article_id: bc5e181e05c35d31bf4e
source_content_hash: e0395cde02ffd22d604e36d7ee7d2bbb2188b7d57a79a670323775afbbf3dba8
generated_at: '2026-11-13T15:45:02+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: e0395cde02ffd22d604e
source_anchor: The model takes as input one or more observations of the target object
  in
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:45:02+00:00'
  source_content_hash: e0395cde02ffd22d604e36d7ee7d2bbb2188b7d57a79a670323775afbbf3dba8
---

# 通过域随机化与自回归生成模型学习机器人抓取

报告研究仅用非写实模拟物体训练抓取模型的泛化能力：将ShapeNet网格分解为凸部件，再随机组合、缩放生成物体，构建百万场景训练集，每个物体记录2000次抓取尝试，并与真实形状网格及混合训练集比较。模型用卷积网络编码深度图，自回归预测离散抓取坐标的联合分布，通过束搜索产生20个候选，再由独立训练的手部相机图像评分网络选择执行动作；在MuJoCo中，以抬升物体30厘米为成功标准，随机物体训练的完整模型在未见YCB物体上达到92%成功率，单独使用自回归模型为89%，前20个候选在96%的测试物体上包含成功抓取。实体Fetch机器人采用仅自回归的模型及单张俯视深度图，在30个未见物体中成功抓取24个，即80%；报告同时指出，主要模拟结果限制于直立抓取，完整六维抓取表现约低10%，透明物体、密度不均物体及极不规则形状仍会导致失败。

**阅读价值：**为减少真实抓取数据采集提供参考：可比较程序化物体多样性、训练规模与真实形状数据的作用，并通过候选覆盖率和最终执行成功率区分抓取生成器与评分器的瓶颈。

**证据与限制：**92%来自模拟中的完整两阶段模型，80%来自仅30个物体的实体试验，且使用不同模型配置，不能视为同一系统的直接对照。实验主要针对单物体和平行夹爪；杂乱场景、工具使用及加入视觉伺服均属于后续研究方向。

[原文](https://arxiv.org/pdf/1710.06425)
