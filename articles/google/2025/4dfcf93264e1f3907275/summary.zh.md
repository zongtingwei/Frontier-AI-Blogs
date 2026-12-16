---
article_id: 4dfcf93264e1f3907275
source_content_hash: 249eff2ab1381a85650bcb470c44b26e1112a82d0ce0b22f6d820ac1c479549c
generated_at: '2026-12-16T04:06:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 249eff2ab1381a85650b
source_anchor: "trained directly to minimize the continuous rank probability\n   \
  \                                      score (CRPS) of per-location forecasts"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:06:54+00:00'
  source_content_hash: 249eff2ab1381a85650bcb470c44b26e1112a82d0ce0b22f6d820ac1c479549c
  reading_scope: full_text
---

# FGN 技术报告：基于边际分布训练的联合概率天气预报模型

这是 Google DeepMind 的技术报告，介绍功能生成网络 FGN（Functional Generative Networks）用于全球中期集合概率天气预报。方法上，FGN 用 4 个独立训练的模型（deep ensembles）刻画认知不确定性，每个模型通过低维（32 维）噪声向量注入条件归一化层、等价于在参数空间采样扰动，来刻画偶然不确定性；训练仅以各位置边际分布的 fair CRPS 为损失，先在 ERA5 上分阶段预训练，再用 HRES-fc0 做最多 8 步自回归微调。模型采用类似 GenCast 的 GNN 编码器加图 Transformer 处理器，但更大（约 180m 参数，latent 维度 768、24 层），6 小时步长生成 15 天预报。在 2023 年 HRES-fc0 测试年上，FGN 的 CRPS 在 99.9% 目标上优于 GenCast（平均改善 6.5%），集合均值 RMSE 全面更优（平均 5.8%），空间池化 CRPS 平均改善 8.7%/7.5%，热带气旋路径误差在 3-5.5 天提前期约相当于提前 24 小时（p<0.05），对 ENS 的 CRPS 平均改善超 10%。生成单条 15 天轨迹在单块 TPU v5p 上不到 1 分钟，比 GenCast 快约 8 倍。报告还讨论了'蜂窝状'网格伪影、个别坏训练种子导致的不稳定 rollout 等局限。

**阅读价值：**可了解仅用边际 CRPS 损失训练却在参数空间注入低维噪声从而捕获联合空间结构的建模思路，以及其与 GenCast/ENS 在确定性、概率性、极端天气 REV 和气旋路径上的对比结果与消融（模型大小、集成、自回归训练的贡献），对概率集合预报模型设计和评测方法有直接参考价值。

**证据与限制：**结果基于 ERA5/HRES-fc0 数据和 2023 年测试年、IBTrACS 气旋真值及 TempestExtremes 跟踪器，属模型自报评测而非业务独立验证；部分路径改善源于 6 小时步长（报告用 12h 版本做了消融）；存在蜂窝状伪影、坏种子不稳定 rollout、个别 REV 场景无显著优势；FGN 比 ENS 对比时 CRPS 估计量的独立性假设不完全满足； precipitation 因真值质量存疑仅放附录。

[原文](https://arxiv.org/pdf/2506.10772)
