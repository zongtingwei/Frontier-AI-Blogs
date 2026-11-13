---
article_id: f6569db76f5c2b1cd6ce
source_content_hash: e1d11ef53f93e49f34c9d4b66cf83efc36b9acbfcc492ddfba6dcdb20ac23439
generated_at: '2026-11-13T15:45:54+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: e1d11ef53f93e49f34c9
source_anchor: combination results in a highly discriminative metric with unbiased
  mini-batch gradients.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:45:54+00:00'
  source_content_hash: e1d11ef53f93e49f34c9d4b66cf83efc36b9acbfcc492ddfba6dcdb20ac23439
---

# OT-GAN：以最优传输和小批量能量距离改进图像生成

报告提出 OT-GAN，将原始形式的最优传输与能量距离结合，以两组独立真实样本批次和两组生成样本批次构造训练目标，通过生成批次之间的排斥项纠正直接使用小批量传输距离带来的梯度偏差；传输成本采用对抗学习特征空间中的余弦距离，使用 Sinkhorn 算法求匹配且不反向传播经过匹配过程，生成器更新频率高于判别器。实验中，八高斯混合任务在固定判别器后仍覆盖全部模式，CIFAR-10 在批量大小为8000时取得 Inception score 8.47±0.12，随机匹配和固定像素空间成本的消融结果分别为4.64和4.93，支持最优匹配与学习成本函数的作用。报告还在 ImageNet 犬类子集和文本条件鸟类生成上分别得到8.97±0.09和3.84±0.05，但稳定性明显依赖大批量，除玩具实验外均使用8块 GPU 训练数日，统计一致性的论述也依赖成本函数满足相应条件。

**阅读价值：**可用于研究生成模型损失中的批次偏差、模式覆盖与最优传输匹配，并参考随机匹配、固定成本函数和批量大小消融来定位性能收益及计算代价。

**证据与限制：**结果限于报告中的图像生成基准及当时选取的对照，主要量化指标为 Inception score，不能据此认定所有生成质量维度均改善；固定判别器下的性质需要成本函数不退化，小批量训练仍可能不稳定，表征用于其他任务仅有初步探索。

[原文](https://arxiv.org/pdf/1803.05573)
