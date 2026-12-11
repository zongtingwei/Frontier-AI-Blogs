---
article_id: bc37d5969edc18ccd84d
source_content_hash: f4ef8212911d7d7a2340c83076ea9e36a18722064bf3068c7e020a93c90abca7
generated_at: '2026-12-11T03:01:59+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f4ef8212911d7d7a2340
source_anchor: CLIP can be applied to any visual classification benchmark by simply
  providing the names of the visual categories
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:01:59+00:00'
  source_content_hash: f4ef8212911d7d7a2340c83076ea9e36a18722064bf3068c7e020a93c90abca7
  reading_scope: full_text
---

# OpenAI 官方博客介绍 CLIP：用自然语言监督连接文本与图像的零样本视觉模型

OpenAI 官方博客介绍 CLIP（Contrastive Language–Image Pre-training），通过对比学习目标，在互联网图文对上训练模型，任务是从 32,768 个随机采样的文本片段中选出与给定图像配对的一条。该模型可零样本应用于 30 多个数据集（含细粒度分类、地理定位、视频动作识别和 OCR），零样本在 ImageNet 上达到 ResNet-50 相当的性能而未使用其 1.28M 标注样本，并将“鲁棒性差距”最多缩小 75%。博客还报告了局限：在计数、细粒度分类（如汽车型号、花卉品种）和 MNIST 手写数字（仅 88% 准确率）上表现弱，且对提示措辞敏感，并讨论了类别设计导致的偏差和名人识别相关的隐私风险。

**阅读价值：**了解 CLIP 的训练目标、算法效率设计（对比目标比 image-to-caption 方法在零样本 ImageNet 上效率高约 4 到 10 倍，Vision Transformer 再带来 3 倍计算效率提升）及其零样本应用方式、已知局限与偏差风险，适合需要评估图文预训练模型能力边界的读者。

**证据与限制：**内容来自 OpenAI 官方博客的自我报告，属模型评测结果而非独立复现；博客明确列出失败场景（抽象任务、极细粒度分类、预训练分布外图像），名人识别性能亦低于生产级模型；文中数据截至博客发布时，不代表后续版本表现。

[原文](https://openai.com/index/clip)
