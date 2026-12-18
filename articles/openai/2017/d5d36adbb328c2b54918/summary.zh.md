---
article_id: d5d36adbb328c2b54918
source_content_hash: fe6d143b02e51765d3c5c6c52b2925b853a2507c38abec8c715300e7614042ce
generated_at: '2026-12-18T01:57:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fe6d143b02e51765d3c5
source_anchor: running on a computing cluster of 80 machines and 1,440 CPU cores
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:35+00:00'
  source_content_hash: fe6d143b02e51765d3c5c6c52b2925b853a2507c38abec8c715300e7614042ce
  reading_scope: full_text
---

# OpenAI介绍进化策略（ES）作为强化学习的可扩展替代方案

OpenAI在博客中介绍用进化策略（ES）优化策略网络参数：每次对参数向量加高斯噪声生成约100个候选，独立评估各候选总回报，再按回报加权求和更新参数，无需反向传播。在MuJoCo和Atari基准上，ES在1440个CPU核心上10分钟训练出3D人形行走器（32核A3C约需10小时），720核1小时的Atari表现与A3C一天训练相当，但按样本数衡量数据效率最差低约10倍。ES优势包括高并行性（只需传输标量）、超参数更少、对稀疏奖励更稳健，局限在于参数加噪声必须引起行为差异才能产生梯度信号。

**阅读价值：**帮助研究者在分布式RL场景中评估ES替代方案，博客给出核心算法的简短代码示例，并开源了GitHub入门代码库与论文（arXiv:1703.03864）供复现。

**证据与限制：**结论仅适用于需采样估计期望奖励梯度的强化学习场景；监督学习不受影响，MNIST上用ES估梯度比反向传播慢可达1000倍。数据与结果为OpenAI当时的实验报告，ES在部分MuJoCo任务上未能超过TRPO，且Montezuma's Revenge等任务上存在探索困难。

[原文](https://openai.com/index/evolution-strategies)
