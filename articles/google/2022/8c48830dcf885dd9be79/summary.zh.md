---
article_id: 8c48830dcf885dd9be79
source_content_hash: d95595365728d41f19f9057000a9a0c1b2eb0b542a456cea9adbd39dea93ecf9
generated_at: '2026-11-16T15:44:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d95595365728d41f19f9
source_anchor: Imagen achieves a new state-of-the-art FID score of 7.27 on the COCO
  dataset
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:06+00:00'
  source_content_hash: d95595365728d41f19f9057000a9a0c1b2eb0b542a456cea9adbd39dea93ecf9
  reading_scope: full_text
---

# Imagen技术报告：基于大型语言模型的文生图扩散模型

该报告介绍Imagen，一个级联文本生成图像扩散模型：冻结的T5-XXL（4.6B参数）文本编码器将文本映射为嵌入序列，经64×64基础扩散模型生成图像，再由两个文本条件超分辨率扩散模型上采样至256×256和1024×1024，均采用classifier-free guidance。关键发现是仅用文本语料预训练的大型语言模型作为文本编码器非常有效，且扩大文本编码器规模比扩大U-Net规模更能提升采样质量与图文对齐；报告还提出动态阈值（dynamic thresholding）采样技术以支持更大guidance权重，以及收敛更快、更省内存的Efficient U-Net。评测方面，Imagen在COCO零样本FID-30K达到7.27，优于DALL-E 2（10.39）和GLIDE（12.24）等，人类评估者认为其生成图像的图文对齐与COCO参考图像相当；报告同时提出含11类、约200条提示的DrawBench基准，人类评测显示Imagen在图像保真度和图文对齐上均优于DALL-E 2、GLIDE、Latent Diffusion和VQ-GAN+CLIP。报告训练使用约460M内部图像-文本对加约400M Laion数据集。

**阅读价值：**可用于了解文生图扩散模型的关键设计依据：冻结大型语言模型文本编码器的规模化效果、动态阈值与噪声条件增强等采样技巧、文本cross attention条件方式，以及DrawBench这一多维评测基准的构成与人工评估协议，对设计或评测文生图系统有直接参考意义。

**证据与限制：**报告明确指出训练数据来自未经充分审核的网络抓取数据集，审计发现LAION-400M含不当内容，模型继承社会偏见，内部初步评估显示其倾向生成浅肤色人物、职业图像符合西方性别刻板印象，且生成人物图像保真度明显下降（去除人物后偏好率从39.5%升至43.9%）；因此官方当时未公开代码或演示。FID与CLIP分数本身有局限，人工评测基于COCO与DrawBench特定提示集，结果不能直接推广到其他场景。

[原文](https://arxiv.org/pdf/2205.11487)
