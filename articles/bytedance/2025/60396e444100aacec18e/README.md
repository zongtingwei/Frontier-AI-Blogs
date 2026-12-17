# Depth Anything 3：单Transformer多视角空间重建

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-27

博客介绍视觉空间重建模型 Depth Anything 3（DA3）：以单一 Transformer、输入自适应跨视角自注意力和双 DPT 头，从视觉 token 预测深度图与射线图，用统一“depth-ray”表示覆盖三维几何信息，避免任务专用模块。官方报告称，DA3 的相机位姿精度和几何重建精度平均分别超过此前 SOTA 模型 VGGT 35.7%和23.6%，并提升单目深度估计基准表现。

### 用途

为任意视角三维重建提供结构较简、输出表示统一的建模思路；博客当时同时公开技术报告、代码及演示入口，便于核对方法和复现实验。

### 证据与限制

这是简短的官方介绍，正文未列出数据集、指标定义、计算成本或逐任务结果，35.7%和23.6%只能按官方比较口径理解。页面后续内容不完整，不能据此推断更多能力或独立验证结论。

[原文](https://seed.bytedance.com/en/blog/depth-anything-3-a-single-transformer-architecture-for-space-reconstruction-from-any-views)
