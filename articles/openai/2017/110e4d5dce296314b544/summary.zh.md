---
article_id: 110e4d5dce296314b544
source_content_hash: c5f0ebb1ec7a375d1727fabf525c28e4659b1cafbab8fe9c6812802e8bb0a9ee
generated_at: '2026-11-13T15:45:58+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: c5f0ebb1ec7a375d1727
source_anchor: We used AIS to estimate log-likelihoods for all models under consideration.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:45:58+00:00'
  source_content_hash: c5f0ebb1ec7a375d1727fabf525c28e4659b1cafbab8fe9c6812802e8bb0a9ee
---

# 解码器式生成模型的对数似然估计与定量评估

报告提出用退火重要性采样（AIS）评估解码器式生成模型，通过逐步连接先验与后验的中间分布及哈密顿蒙特卡洛转移估计对数似然，并在模型生成的数据上用双向蒙特卡洛（BDMC）检验误差；为使GAN和GMMN的似然有定义，评估加入固定方差的球形高斯观测模型。实验在MNIST上比较两种规模的VAE、GAN和GMMN，通常采用16条独立链和一万个中间分布，表中VAE-50、GAN-50和GMMN-50的测试对数似然分别约为991、627和593 nats，而KDE不仅低估分数，还错误排列部分模型；二值MNIST实验中，以编码器初始化AIS可用约十分之一的中间分布获得接近的估计。训练与测试差距显示所测GAN和GMMN的过拟合程度小于VAE，近似后验重建则提示前两者遗漏部分细粒度模式，但BDMC误差界只在模拟数据上得到验证，不能直接保证真实测试数据的估计精度。

**阅读价值：**为生成模型比较提供可校验的似然评估方案，并展示如何借助训练曲线与后验重建区分估计器偏差、编码器过拟合和模式遗漏，适合作为评估设计参考。

**证据与限制：**实验仅覆盖MNIST和所选全连接架构，固定球形高斯观测模型限制了比较范围，分数不能直接与更灵活的观测模型比较。正文称六个模型中五个BDMC间隙小于1 nat，但表2有两个非GAN-50模型略高于1 nat；对数似然本身也不能完整衡量生成质量。

[原文](https://arxiv.org/pdf/1611.04273)
