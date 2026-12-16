---
article_id: 2ac043729bf734ad6a4d
source_content_hash: 0f617f5d42a95fdc202bc143d41c234ed83fb6909a92c15526201f743bc42ba3
generated_at: '2026-12-16T04:23:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0f617f5d42a95fdc202b
source_anchor: SeedVR is over 2× faster than existing diffusion-based video restoration
  approaches
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:50+00:00'
  source_content_hash: 0f617f5d42a95fdc202bc143d41c234ed83fb6909a92c15526201f743bc42ba3
  reading_scope: full_text
---

# SeedVR：基于扩散Transformer的通用视频修复技术报告

报告提出 SeedVR，一个面向通用视频修复的扩散Transformer模型，参数量约2.48B（2.2B主模型加视频自编码器等组件），基于SD3-Medium初始化。核心设计包括：Swin-MMDiT模块，用64×64的大窗口移位注意力替代全注意力，并通过窗口内3D RoPE和可变尺寸窗口处理任意分辨率边界；从头训练的因果视频自编码器CVVAE，时间压缩4倍、空间压缩8倍、16个latent通道，在对比评测中rFVD为1.85，比第二低的CogVideoX低69.5%。训练方面，模型在256张H-100 GPU上训练约3万GPU小时，使用约1000万图像和500万视频的混合数据，采用渐进式分辨率与时长训练（从5帧256×256到21帧768×768）、预计算latent与文本嵌入（提速4倍）、以及向低质量条件注入随机噪声的策略。评测覆盖合成数据（SPMCS、UDM10、REDS30、YouHQ40）、真实视频（VideoLQ）和AI生成视频（AIGC38），在6个基准中的4个上取得领先，感知类指标（DISTS、LPIPS、DOVER等）表现突出，推理速度比现有扩散式修复方法至少快2倍。

**阅读价值：**帮助视频修复与生成方向的研究者了解如何在扩散Transformer中以移位窗口注意力替代全注意力，从而摆脱patch采样和分辨率限制；报告中关于窗口大小、时间窗口长度的消融实验（5×64×64为最终选择）和训练效率策略（预计算latent、渐进训练）可为大规模视频模型训练提供参考；CVVAE的设计与VAE对比数据也可用于评估视频latent压缩方案。

**证据与限制：**该模型参数量和算力需求大（约3万H100 GPU小时），训练数据包含内部数据，未完全开源可复现细节。在PSNR、SSIM等像素级保真指标上不如部分非扩散方法（如REDS30上PSNR 20.44低于RealViFormer的23.34），报告称其侧重感知质量。评测的合成数据退化方式与训练退化设置一致，真实世界泛化效果依赖无参考指标衡量。速度与性能对比基于报告当时公布的测试设置，为作者自报结果。

[原文](https://arxiv.org/pdf/2501.01320)
