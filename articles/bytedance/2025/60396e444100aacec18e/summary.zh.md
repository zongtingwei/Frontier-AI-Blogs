---
article_id: 60396e444100aacec18e
source_content_hash: 9fe2d8592425f81237e64ed646be21237a8db81184e36b7c27b2334f1e1cb94e
generated_at: '2026-11-16T08:43:43+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9fe2d8592425f81237e6
source_anchor: surpasses prior SOTA VGGT by an average of 35.7% in camera pose accuracy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:43+00:00'
  source_content_hash: 9fe2d8592425f81237e64ed646be21237a8db81184e36b7c27b2334f1e1cb94e
  reading_scope: full_text
---

# Depth Anything 3：基于单一 Transformer 的多视角空间重建模型

字节跳动博客介绍 Depth Anything 3（DA3）视觉空间重建模型。该模型仅用单一 Transformer，配合输入自适应的跨视角自注意力机制和双 DPT 头，用统一的 depth-ray 表示直接预测深度与射线图，无需迭代优化。官方报告称在相机位姿精度上较此前 SOTA VGGT 平均提升 35.7%，几何重建精度提升 23.6%，并在单目深度估计上刷新基准。

**阅读价值：**读者可了解该模型“极简建模”的设计思路与 depth-ray 统一表示；模型代码、技术报告（arXiv:2511.10647）和 HuggingFace Demo 已公开，可用于多视角 3D 重建与单目深度估计的实验或部署参考。

**证据与限制：**性能数字来自官方自报评测，博客未给出各基准的详细实验设置与对比条件；技术报告与代码的可用性和复现效果需以原仓库为准。

[原文](https://seed.bytedance.com/en/blog/depth-anything-3-a-single-transformer-architecture-for-space-reconstruction-from-any-views)
