---
article_id: 103fdba8be0188a7464b
source_content_hash: f8ce2e9226790a82ad51b1471a09fa774fbd4353ec07fc43561b3a4f1b8b155d
generated_at: '2026-11-16T12:49:01+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f8ce2e9226790a82ad51
source_anchor: the ByteDance Seed team had 12 papers accepted, 4 of which are highlight
  papers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:49:01+00:00'
  source_content_hash: f8ce2e9226790a82ad51b1471a09fa774fbd4353ec07fc43561b3a4f1b8b155d
  reading_scope: full_text
---

# ByteDance Seed 在 CVPR 2025 录用 12 篇论文

博客介绍 CVPR 2025（2025 年 6 月 11–15 日，美国纳什维尔）上 ByteDance Seed 团队录用 12 篇论文，其中 4 篇为 Highlight，覆盖视觉推理、视觉建模、3D 视觉与工业应用，并详细解读 6 篇：PAR 并行自回归视觉生成（图像生成加速 3.6–9.5 倍、FID 退化 0–0.7，视频生成加速 12.6 倍）；Video Depth Anything 超长视频深度估计（精度较前最高模型提升超 10%，速度快 10 倍以上，V100 上紧凑版达 30 FPS）；SeedVR 通用视频修复（2.48B 参数、Swin-MMDiT 窗口注意力与 CVVAE，6 个基准中 4 个达 SOTA）；X-Dyna 单图人像动画（DTFVD 1.518，较 MagicAnimate 提升超 50%）；DiG 门控线性注意力扩散模型（1792×1792 分辨率训练快 2.5 倍、省 75.7% 显存）；Dora-VAE 3D 形状自编码器（潜空间缩小至少 8 倍且重建质量对标 XCube-VAE）。展位 1101 展示 Seedance 1.0、Seedream 3.0、Seed1.5-VL、SeedEdit 3.0、BAGEL，并有两场技术演讲。

**阅读价值：**读者可按方向快速了解视觉生成加速、长视频深度、视频修复、人像动画、高效扩散骨干与 3D 生成各论文的核心方法与官方报告数据，并获取 arXiv 与代码链接。

**证据与限制：**各论文指标为作者自报实验结果，未附复现细节；博客为摘要式解读，方法与数据细节需查阅论文原文。

[原文](https://seed.bytedance.com/en/blog/meet-seed-at-cvpr-2025-12-papers-accepted-and-2-talks)
