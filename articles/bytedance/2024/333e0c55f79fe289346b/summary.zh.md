---
article_id: 333e0c55f79fe289346b
source_content_hash: 378491bacdb33e68810339bb7fc2ec8be1f49789e1c67fd8435de4cf71826a19
generated_at: '2026-11-16T15:43:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 378491bacdb33e688103
source_anchor: DiG-S/2 is 2.5× faster and saves 75.7% GPU
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:31+00:00'
  source_content_hash: 378491bacdb33e68810339bb7fc2ec8be1f49789e1c67fd8435de4cf71826a19
  reading_scope: full_text
---

# DiG：基于门控线性注意力的高效扩散模型技术报告

报告提出 DiG（Diffusion Gated Linear Attention Transformers），将具有亚二次复杂度的门控线性注意力（GLA）引入二维扩散主干，以替代 DiT 中的二次复杂度自注意力。针对线性模型单向扫描缺乏局部感知的问题，设计了轻量的空间重定向与增强模块（SREM），通过块级交替转置/翻转控制四个扫描方向，并加入恒等初始化的 3×3 深度卷积提供局部感知；同时提供 plain 和 U-shape 两种架构（S/B/L/XL 四档规模，4.10–89.40 Gflops）。训练遵循 DiT 配方（AdamW，学习率 1e-4，EMA 0.9999，DDPM 简单损失加全损失训练协方差），在 ImageNet 256×256 类条件生成上，DiG-XL/2（400K 迭代）FID 为 18.53，优于同超参数的 DiT-XL/2 的 19.47；带 classifier-free guidance 的 DiG-XL/2（1.2M）FID 为 2.07，DiT-XL/2-G（7M）为 2.27。效率方面，1792 分辨率下 DiG-S/2 训练速度为 DiT-S/2 的 2.5 倍并节省 75.7% GPU 显存；1024 分辨率下 DiG-XL/2 比 Mamba 类模型快 4.2 倍，2048 分辨率下比 FlashAttention-2 的 DiT 快 1.8 倍。512 分辨率上 U-DiG-S/1 相比 DiG-S/2 FID 提升超过 16.2。

**阅读价值：**为构建长序列（高分辨率图像等）扩散模型提供了线性复杂度主干的具体设计方案：SREM 的块级扫描与恒等初始化 DWConv 消融结果可直接指导线性注意力用于视觉扩散的工程实现；报告给出的各分辨率速度/显存对比（图2、图3）和 ImageNet FID 基线可用于评估是否采用该架构替代 DiT。

**证据与限制：**效率优势主要在 512 及以上分辨率体现，256 分辨率下与 DiT 相当而非更快；报告指出在 DiG 之上构建类似 Sora 的大型基础模型仍有待探索；结果限于 ImageNet 类条件图像生成，未验证视频或音频生成；训练迭代数（400K/1.2M）低于 DiT-XL/2-G 的 7M，比较需注意训练预算差异。

[原文](https://arxiv.org/pdf/2405.18428)
