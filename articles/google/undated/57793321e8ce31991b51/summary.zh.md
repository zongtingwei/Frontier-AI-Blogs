---
article_id: 57793321e8ce31991b51
source_content_hash: 60212de8140643df8db760353bb14a6de54e86b2eb7f4763fd7b66d3db3f2ba5
generated_at: '2026-11-16T15:49:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 60212de8140643df8db7
source_anchor: cross-attention module that maps a byte array (e.g. an
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:18+00:00'
  source_content_hash: 60212de8140643df8db760353bb14a6de54e86b2eb7f4763fd7b66d3db3f2ba5
  reading_scope: full_text
---

# Perceiver：基于迭代注意力的通用感知架构技术报告

该报告提出 Perceiver，一种基于 Transformer 的通用感知架构，核心是用非对称交叉注意力将高维输入（如图像 50,176 个像素）蒸馏到很小的潜在瓶颈（如 512 个潜在单元），再在潜在空间用深层 Transformer 自注意力处理，复杂度从 O(M²) 降为 O(MN+LN²)，并将网络深度与输入大小解耦。通过迭代交叉注意力反复查询原始输入，并配合 Fourier 特征位置编码和权重共享（ImageNet 上参数减少约 10 倍）。评测结果：ImageNet top-1 78.0%（FF 输入），与 ResNet-50（77.6）和 ViT-B-16（77.9）相当，且在置换 ImageNet 上保持不变而 ViT、ResNet 显著下降；AudioSet 上原始音频 38.4 mAP、音视频融合 43.5 mAP（后续调优至 44.2），接近当时最优；ModelNet40 点云分类 85.7%，优于通用基线但低于专门的 PointNet++（91.9）。报告还展示了注意力图可视化并详细讨论消融实验。

**阅读价值：**适合了解如何在统一架构下处理图像、音频、视频和点云等多模态大输入：交叉注意力瓶颈的复杂度设计、Fourier 特征位置编码的参数化方法（可独立控制频带数与截止频率）、权重共享缓解过拟合的策略，以及消融实验中交叉注意力次数、排列方式等对性能的具体影响，可直接参考其超参数设置和训练协议（LAMB 优化器、RandAugment 等）。

**证据与限制：**结论限于报告所测试的分类任务与数据集（ImageNet、AudioSet、ModelNet40），均为监督分类设定，未涉及预训练或生成任务；ImageNet 结果依赖 Fourier 特征位置编码带来的 2D 结构先验，使用完全学习式位置编码时性能降至 70.9% 且 8 次交叉注意力出现训练不稳定；音视频融合仍低于使用分离模型与后期融合的最优方法（46.2 mAP）；点云任务未使用 PointNet++ 所用的几何特征和高级增广，比较不完全公平；AudioSet 结果曾因评测 bug 修正，v1 数字不可信。

[原文](https://arxiv.org/pdf/2103.03206)
