---
article_id: 8e6b1c07d0ac437b5810
source_content_hash: 6ccf638f6b40f80bed963b43db2ef0438a94d7ff76b6fcfda70081540a11afb1
generated_at: '2026-12-16T03:45:30+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6ccf638f6b40f80bed96
source_anchor: absorbed nearly twice as much energy as the rectangular blank while
  weighing less
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:29+00:00'
  source_content_hash: 6ccf638f6b40f80bed963b43db2ef0438a94d7ff76b6fcfda70081540a11afb1
  reading_scope: full_text
---

# Mazda 与 OpenAI 用 Astra 探索 AI 汽车工程设计

博客介绍 OpenAI 与 Mazda 合作，用 Astra 自主完成碰撞吸能盒设计（仿真中吸能接近矩形坯料两倍、峰值力不变）和前脸面板优化（24小时内测试数十个设计，局部压力亏损降低12.8%，但整车风阻反而上升）。随后用四组各四个智能体并行优化 2017 Mazda CX-5，OpenFOAM 长仿真估计整车风阻降低9.3%。Astra 基于 DrivAerML 数据集构建代理模型，风阻预测误差从零样本5.7%降至0.95%，并用代理模型在四小时内探索超1200个设计，预测风阻降低8%。

**阅读价值：**了解 AI 智能体在碰撞安全与空气动力学仿真优化中的具体工作流（Codex skills、Siemens NX、HyperMesh、OpenFOAM）、多智能体协作模式，以及代理模型加速设计探索的方法与误差数据。

**证据与限制：**主要结果基于仿真，如前脸改进在更高保真 STAR-CCM+ 整车仿真中导致后部风阻增加；代理模型优化存在被模型误差利用的风险；未报告实车风洞或物理实验验证。碰撞吸能与内测任务评分均为官方自报结果。

[原文](https://openai.com/index/mazda-openai-automotive-design-astra)
