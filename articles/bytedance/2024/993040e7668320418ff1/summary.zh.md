---
article_id: 993040e7668320418ff1
source_content_hash: 534d5a5b78e9b4a1cc5461198217deb39bc618708e6156055e7e5e6ee2a7e63f
generated_at: '2026-11-16T15:43:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 534d5a5b78e9b4a1cc54
source_anchor: we propose 3DitScene, a novel and unified
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:27+00:00'
  source_content_hash: 534d5a5b78e9b4a1cc5461198217deb39bc618708e6156055e7e5e6ee2a7e63f
  reading_scope: full_text
---

# 3DitScene：基于语言引导解耦高斯泼溅的3D场景编辑技术报告

该报告提出3DitScene框架，将单张场景图像提升为3D高斯（3DGS）表示，先用深度模型（GeoWizARD）估计深度并复制像素初始化，再借助Stable Diffusion修复与Score Distillation Sampling（SDS）在新增视角上扩展3DGS。随后通过MobileSAM分割并用OpenCLIP将语言特征蒸馏到高斯的语义嵌入中，实现场景的物体级解耦，用户可用文本提示或边界框选中物体，进行平移、旋转、删除、重风格化等编辑，同时可指定相机内外参调整视角。相比AnyDoor、Object 3DIT、Image Sculpting、AdaMPI、LucidDreamer等基线，25人用户研究中该方法在一致性上获65.4%人类偏好、质量上获64.0%，GPT-4v评分趋势一致。消融实验表明布局增强可改善被遮挡区域的优化，深度修复方法优于启发式对齐。

**阅读价值：**了解如何将2D生成先验（Stable Diffusion、SDS）与CLIP语义蒸馏结合到显式3D高斯表示中，实现单图场景的物体级编辑与视角控制；报告给出了完整的训练损失设计、消融证据与用户研究流程，可用于3D感知图像编辑方法的实现参考与基线对比。

**证据与限制：**结果基于报告自建的20个样本用户研究与定性对比，各基线在各自坐标体系下评测，非完全统一设定；该方法依赖深度估计、SAM、CLIP等模型的质量，报告未报告客观定量指标，也未讨论失败案例或计算成本。

[原文](https://arxiv.org/pdf/2405.18424)
