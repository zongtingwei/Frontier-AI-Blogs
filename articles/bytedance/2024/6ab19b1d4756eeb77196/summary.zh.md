---
article_id: 6ab19b1d4756eeb77196
source_content_hash: 44ec591fa8bdd09c3d23c913236b013ecc16a08c2269b085b8052f0e5c9c91a9
generated_at: '2026-11-16T15:43:13+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 44ec591fa8bdd09c3d23
source_anchor: FlowAR-H (1.9B parameters, FID 1.65), sets a new state-of-the-art
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:12+00:00'
  source_content_hash: 44ec591fa8bdd09c3d23c913236b013ecc16a08c2269b085b8052f0e5c9c91a9
  reading_scope: full_text
---

# FlowAR：逐尺度自回归图像生成结合 Flow Matching 的技术报告

报告提出 FlowAR，一种改进 VAR 逐尺度自回归建模的类条件图像生成方法。针对 VAR 复杂固定的尺度序列 {1,2,3,4,5,6,8,10,13,16} 及其与多尺度残差 VQGAN 分词器的紧耦合，FlowAR 采用简化尺度设计 {1,2,4,8,16}，通过对最高分辨率连续 VAE latent 直接下采样构造各尺度 token map，从而兼容任意现成 VAE（DC-AE、SD-VAE、MAR-VAE 均可）。生成器由自回归 Transformer 产生各尺度语义条件，配合逐尺度 flow matching 模型预测 velocity 将噪声变换为目标分布，并通过 Spatial-adaLN 按位置注入语义。在 ImageNet-256 类条件生成上，FlowAR-H（1.9B 参数）取得 FID 1.65，FlowAR-L（589M）FID 1.90，超过同规模的 VAR-d20（2.95）及更大的 VAR-d30（1.97）。消融显示 latent 下采样（FID 3.61）显著优于图像下采样（12.19），逐尺度预测优于逐 token 预测，Spatial-adaLN 优于其他语义注入方案。

**阅读价值：**可用于了解如何简化逐尺度自回归架构并解耦分词器与生成器；其消融实验（尺度配置、语义注入方式、tokenizer 兼容性）为设计 scale-wise 生成模型提供具体设计选择与数据依据。

**证据与限制：**评测限于 ImageNet-256 类条件生成，未涉及文本到图像或更高分辨率；FID 等指标基于 ImageNet 基准的自动评价；VAR 结果使用其官方 GitHub 代码与权重评测，且报告称 VAR 训练细节当时未公开；训练设置（400 epoch、batch 1024）与模型规模下的结论不必然迁移到其他数据集或任务。

[原文](https://arxiv.org/pdf/2412.15205)
