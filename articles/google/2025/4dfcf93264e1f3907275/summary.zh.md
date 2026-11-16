---
article_id: 4dfcf93264e1f3907275
source_content_hash: 743dc7b018034d7b40c7dbbc6a959570c03a2f6b1391949ec015b15757c7acd8
generated_at: '2026-11-16T15:42:59+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 743dc7b018034d7b40c7
source_anchor: FGN generates ensembles via learned model-perturbations with an ensemble
  of appropriately constrained models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:59+00:00'
  source_content_hash: 743dc7b018034d7b40c7dbbc6a959570c03a2f6b1391949ec015b15757c7acd8
  reading_scope: full_text
---

# FGN：基于边际分布训练的联合概率天气预报技术报告

本报告介绍 Google DeepMind 的 FGN（functional generative networks）概率集合天气预报方法。FGN 用 4 个独立训练的模型构成模型集成以刻画认知不确定性，每个模型通过 32 维噪声向量经条件归一化层注入参数扰动以刻画偶然不确定性；模型仅以各位置变量的 CRPS（fair 估计）边际损失训练，却在 0.25° 分辨率、6 小时步长、15 天预报中捕捉到空间与跨变量联合结构。训练数据为 ERA5 预训练加 HRES-fc0 微调（训练至 2022 年，2023 年测试），在 CRPS、RMSE、集合校准、空间池化 CRPS、衍生量和热带气旋路径等指标上全面优于 GenCast（CRPS 平均改进 6.5%，RMSE 平均改进 5.8%，气旋路径在 3-5.5 天领先期平均约领先 24 小时，均 p<0.05）；与 ENS 相比 CRPS 平均改进 10.8%。单条 15 天轨迹推理约 1 分钟，比 GenCast 快 8 倍。报告还指出蜂窝状高频伪影、个别训练种子不稳定等缺陷。

**阅读价值：**可用于了解一种仅用边际 CRPS 损失即可学到联合分布结构的集合预报建模思路，以及其与扩散模型 GenCast 的架构、训练阶段、评测指标（CRPS、spread-skill、REV、谱分析、气旋跟踪）对比细节，为概率天气预报模型设计提供参考。

**证据与限制：**结果基于报告自设的 2023 年 HRES-fc0 测试集和官方自报指标，与 ENS 对比时集合成员数不同且独立性假设不严格成立；降水因地面真值质量存疑被移出主图；热带气旋路径部分改进来自 6 小时步长与 TempestExtremes 跟踪器配合；直接预测气旋的扩展仅为内部初步评估，未含完整验证。

[原文](https://arxiv.org/pdf/2506.10772)
