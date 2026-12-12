---
article_id: 1c6c208e77e87fa6a954
source_content_hash: b80819a3793fd342cfbeb8e1e2b94260ad1df1cc35318a6acc0231f44e38ab1a
generated_at: '2026-12-11T03:18:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b80819a3793fd342cfbe
source_anchor: a semantically layered 3D mesh representation that leverages panoramic
  images as
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:18:51+00:00'
  source_content_hash: b80819a3793fd342cfbeb8e1e2b94260ad1df1cc35318a6acc0231f44e38ab1a
  reading_scope: full_text
---

# HunyuanWorld 1.0 技术报告：从文本或图像生成可探索、可交互的 3D 世界

该报告介绍腾讯混元提出的 HunyuanWorld 1.0，一个从文本或单张图像生成沉浸式、可探索、可交互 3D 世界的框架。针对视频方法缺乏 3D 一致性、3D 方法数据稀缺且表示低效的问题，方法以全景图作为世界代理：先用基于 DiT 的 Panorama-DiT 生成 360° 全景，再通过 VLM 驱动的 agentic 分层将场景拆为天空、背景和多个前景物体层，随后进行跨层对齐的深度估计与分层网格重建，支持 mesh 导出、3DGS 表示和基于 Voyager 视频扩散的长程场景扩展。数据方面构建了含自动过滤与人工标注的全景数据管线。评测显示其全景与 3D 世界生成在 BRISQUE、NIQE、Q-Align、CLIP-I/T 指标上优于 Diffusion360、MVDiffusion、LayerPano3D 等基线，如文本生成全景 Q-Align 4.4、CLIP-T 24.3。报告还介绍网格压缩（Draco 约 90% 压缩）与 TensorRT 推理加速，以及 VR、物理仿真、游戏开发等应用。

**阅读价值：**可用于了解基于全景代理的分层 3D 世界生成完整管线，包括数据清洗、场景分层、深度对齐和网格导出的具体做法；其与既有图形管线兼容、支持物体级操作的思路对 VR 内容制作与游戏开发具有参考价值，可作为相关研究的对比基线。

**证据与限制：**评测以 CLIP 相似度和无参考图像质量指标为主，缺少 3D 重建几何精度的真值对比；长程探索依赖视频扩散外推，可能在未见过区域引入不一致；报告为方法作者自报结果，实际生成质量随场景类型与风格而异，网格重建在遮挡区域仍需补全。

[原文](https://arxiv.org/pdf/2507.21809)
