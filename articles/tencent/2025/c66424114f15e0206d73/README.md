# Hunyuan3D 2.1 技术报告：图像生成带 PBR 材质的高保真 3D 资产

[腾讯混元 报告目录](../../../../indexes/zh/tencent/reports.md) · [原始 PDF](files/f6142fe646f9ff22bacac95118ac952d382088a4c3fb7ccd0f1f8a5f8afd8a93.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2025-06-18

报告介绍 Tencent Hunyuan 团队的 Hunyuan3D 2.1，一个从单张图像生成高分辨率带纹理 3D 资产的教程式技术报告。系统分两个核心组件：Hunyuan3D-DiT 基于 Hunyuan3D-ShapeVAE（采用表面重要性采样和变分 token）以 flow matching 扩散模型生成几何形状；Hunyuan3D-Paint 是网格条件的多视角扩散模型，基于 Disney Principled BRDF 生成 albedo、metallic、roughness 三类 PBR 贴图，采用空间对齐多注意力模块、3D-Aware RoPE 提升跨视角一致性，并用光照不变训练策略生成无光影 albedo 贴图。数据处理方面，形状训练收集 10 万+ 3D 数据（含 ShapeNet、Objaverse 等），纹理训练从 Objaverse-XL 筛选 7 万+ 人工标注数据，预处理涵盖归一化、IGL 水密化、SDF 采样（近表面与均匀各约 249,856 点）、混合表面采样（每模型 124,928 点）及 Hammersley 序列 150 相机条件渲染。评测显示 Hunyuan3D-DiT 在 ULIP/Uni3D 指标上优于 Michelangelo、Trellis、TripoSG 等模型（如 Uni3D-I 0.3213）；Hunyuan3D-Paint 在 CLIP-FID 24.78、LPIPS 0.1211 等指标上优于 SyncMVD-IPA、TexGen 和 Hunyuan3D-2.0。报告完整覆盖数据准备、架构、训练（纹理模型从 Stable Diffusion 2.1 Zero-SNR 检查点初始化，约 180 GPU-days）、评测与部署流程。

### 用途

可作为训练或微调 3D 生成模型的完整参考教程：数据处理管线（水密化、SDF/表面采样参数）、DiT 与 VAE 架构细节、损失函数与训练超参数均给出具体实现，开源代码与权重可用于游戏、虚拟现实、工业设计中的单图转 3D 资产流程。

### 证据与限制

评测基于 ULIP/Uni3D 点云-图文相似度和 FID/LPIPS 等代理指标及定性视觉对比，报告未给出用户研究细节；与商业模型（Model 1、Model 2）仅做可视化对比，未披露其性能数据；结果为官方自报，主要在公开数据集分布的对象上评估，对真实生产场景的泛化能力需使用者自行验证。

[原文](https://arxiv.org/pdf/2506.15442)
