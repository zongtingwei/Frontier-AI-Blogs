---
article_id: 745cade4a69feb19eaa9
source_content_hash: 05a2ba7f60d102b3954e6727947a2a1c6714c8e2c80de755d699128ff8b20ac0
generated_at: '2026-12-18T01:57:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 05a2ba7f60d102b3954e
source_anchor: a reversible generative model which uses invertible 1x1 convolutions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:20+00:00'
  source_content_hash: 05a2ba7f60d102b3954e6727947a2a1c6714c8e2c80de755d699128ff8b20ac0
  reading_scope: full_text
---

# Glow：基于可逆1x1卷积的流式生成模型

博客介绍Glow，一种在NICE和RealNVP基础上扩展的可逆（流式）生成模型，核心改进是引入可学习的可逆1x1卷积替换固定置换，并去掉棋盘掩码层、用激活归一化层替换批归一化以简化架构。在CIFAR-10、Imagenet 32x32/64x64、LSUN等数据集的bits per dimension指标上，Glow在除CIFAR-10外的各项基准上优于此前最佳流式模型RealNVP；模型可在NVIDIA 1080 Ti上约130ms生成256x256样本，潜在空间支持人脸插值与属性操纵，后者仅需少量标注数据且训练阶段无需标签。

**阅读价值：**可用于了解流式生成模型相对GAN、VAE和自回归模型的优势（精确潜在推断、精确对数似然、高效并行采样与推理），以及可逆1x1卷积与LU分解实现等架构细节；博客当时发布了代码和在线可视化工具，适合研究流模型的实现与复现。

**证据与限制：**文中为博客当时发布的评测结果，引用第三方论文未验证；样本质量在降低温度（0.7）下获得；模型约2亿参数、约600层卷积，训练代价高（演示模型在5台机器、每台8块GPU上训练）；博客自述自回归模型与VAE在对数似然上仍优于流式模型，人脸生成实验基于无标签训练加少量标注属性向量。

[原文](https://openai.com/index/glow)
