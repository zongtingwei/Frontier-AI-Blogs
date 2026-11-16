---
article_id: edd489e813d04df6ce79
source_content_hash: d6e9b8db2e5ecb8fe56cf55594c4f0f0812846846ca7638588c249f6868f784c
generated_at: '2026-11-16T15:43:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d6e9b8db2e5ecb8fe56c
source_anchor: FGN achieves better (lower) CRPS than GenCast on 99.9% of the targets
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:05+00:00'
  source_content_hash: d6e9b8db2e5ecb8fe56cf55594c4f0f0812846846ca7638588c249f6868f784c
  reading_scope: full_text
---

# FGN：基于边缘分布训练的联合概率天气预报技术报告

报告介绍 Google DeepMind 的 FGN（functional generative networks）概率集合天气预报方法。FGN 用4个独立训练的模型（每个约1.8亿参数）构成模型集合以刻画认知不确定性，并在条件归一化层注入32维全局噪声向量以刻画偶然不确定性，训练目标仅为各位置的 CRPS（fair 估计），却能生成具有联合空间结构的集合预报。模型在 ERA5 上预训练、HRES-fc0 上微调（含最多8步自回归 rollout），在0.25°分辨率、6小时步长下生成15天预报。对2023年 HRES-fc0 测试：CRPS 在99.9%目标上优于 GenCast（平均提升6.5%，最高18%），集合均值 RMSE 全部目标占优（平均5.8%）；空间池化 CRPS 提升8.7%/7.5%，10米风速与 z300−z500 等派生量分别提升4.8%和7.8%；热带气旋路径误差显著更低（p<0.05），3–5.5天提前期平均相当于约24小时优势。生成单条15天轨迹在单个 TPU v5p 上不到1分钟，比 GenCast 快8倍。

**阅读价值：**提供一种仅用边缘 CRPS 损失即可学到良好联合分布的生成建模思路，可用作概率集合预报与不确定性建模的方法参考；报告给出完整训练阶段、超参数、消融实验（模型规模、集合数、自回归训练的贡献）与评测协议（CRPS、spread-skill、REV、池化 CRPS、功率谱、气旋追踪），便于复现与对比研究。

**证据与限制：**结果基于 ECMWF HRES-fc0 作为地面真值的2023年测试，训练与评测数据源自 ECMWF 再分析/分析场，非独立观测验证；FGN 与 GenCast 的集合均非完全独立，作者自述部分 CRPS 估计量的适用性受限制；报告承认存在 'honeycomb' 网格伪影（尤其低层比湿）、部分变量功率谱高频异常，以及曾发现某个训练种子导致不稳定 rollout 需剔除重训；气旋路径优势部分来自6小时步长对 TempestExtremes 追踪器更友好；直接预测气旋的扩展版本仅为内部初步评估。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/how-we-re-supporting-better-tropical-cyclone-prediction-with-ai/skillful-joint-probabilistic-weather-forecasting-from-marginals.pdf)
