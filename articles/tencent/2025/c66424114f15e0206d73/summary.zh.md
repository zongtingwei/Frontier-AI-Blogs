---
article_id: c66424114f15e0206d73
source_content_hash: bab468ff8c2f8df6632faa5ee8375378a3600f522582db172411e2e465b57fba
generated_at: '2026-12-19T06:55:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bab468ff8c2f8df6632f
source_anchor: the Hunyuan3D-DiT for shape generation and the Hunyuan3D-Paint for
  texture synthesis
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:55:19+00:00'
  source_content_hash: bab468ff8c2f8df6632faa5ee8375378a3600f522582db172411e2e465b57fba
  reading_scope: full_text
---

# Hunyuan3D 2.1 技术报告：图像生成带 PBR 材质的高保真 3D 资产

腾讯混元发布的技术报告（兼教程），系统介绍从单张图像生成高分辨率带纹理 3D 资产的 Hunyuan3D 2.1 系统。系统由两部分组成：Hunyuan3D-DiT 结合 flow matching 扩散模型与 Hunyuan3D-ShapeVAE（采用网格表面重要性采样和变分 token 长度）负责形状生成；Hunyuan3D-Paint 是网格条件的多视角扩散模型，按 Disney Principled BRDF 生成 albedo、metallic、roughness 贴图，引入空间对齐多注意力模块、3D-Aware RoPE 与光照不变训练策略以提升跨视角一致性并生成无光照 albedo。形状生成训练数据为 100K+ 网格（来自 ShapeNet、ModelNet40、Thingi10K、Objaverse 等），纹理训练数据为从 Objaverse-XL 筛选的 70K+ 人工标注数据；纹理模型基于 Stable Diffusion 2.1 的 Zero-SNR 检查点初始化，AdamW 学习率 5×10⁻⁵，约需 180 GPU-days。评测显示 Hunyuan3D-DiT 在 ULIP/Uni3D 指标上优于 Michelangelo、Trellis、TripoSG、Step1X-3D、Direct3D-S2 等模型（如 Uni3D-I 0.3213）；Hunyuan3D-Paint 在 CLIP-FID 24.78、CLIP-I 0.9207 上优于 SyncMVD-IPA、TexGen 与 Hunyuan3D-2.0。报告还完整公开数据处理流程、训练策略与评测方法。

**阅读价值：**可作为训练或微调 3D 生成模型的实操教程：读者可据此复现数据预处理（归一化、watertight 处理、SDF/表面采样、Hammersley 条件渲染）、理解形状与纹理两阶段的模型架构和训练细节，并参考其评测协议（ULIP/Uni3D、FID/CLIP-FID/LPIPS）进行模型对比；分阶段设计也支持只生成无纹理网格或给自定义资产加纹理。

**证据与限制：**报告介绍的是 2025 年 6 月发布的系统版本及当时评测结果；定量对比基于自动指标与视觉比较，评测集构造（如文本描述来自 VLM）可能引入偏差；报告未提供用户研究或下游应用中的长期效果验证；商业模型以 Model 1/Model 2 匿名形式对比，细节有限。

[原文](https://arxiv.org/pdf/2506.15442)
