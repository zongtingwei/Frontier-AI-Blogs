---
article_id: bbacc05c7b3cdae3123a
source_content_hash: 96691dbd2360c56933f020ae16dd3277608d91f20feaca37b09f917b927cf5cf
generated_at: '2026-11-16T11:05:38+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 96691dbd2360c56933f0
source_anchor: SynthID uses two deep learning models — for watermarking and identifying
  — that have been trained together on a diverse set of images.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:38+00:00'
  source_content_hash: 96691dbd2360c56933f020ae16dd3277608d91f20feaca37b09f917b927cf5cf
  reading_scope: full_text
---

# SynthID：识别AI生成图像的水印工具

博客介绍Google DeepMind与Google Cloud合作发布SynthID测试版，通过两个联合训练的深度学习模型将不可感知的数字水印嵌入Imagen生成图像的像素中，并可检测水印以判断图像是否由Imagen生成。官方报告内部测试显示水印在添加滤镜、改变颜色和亮度、JPEG有损压缩等修改后仍可检测。该工具面向使用Vertex AI的少量客户，提供三个置信度级别解读检测结果。

**阅读价值：**了解像素级AI水印的技术原理、与元数据方案的兼容性，以及水印工具在图像识别场景中的实际能力和局限。

**证据与限制：**博客明确说明SynthID并非对抗极端图像操纵的万全方案；当时为有限客户测试版，识别结果只表示图像部分内容可能由Imagen生成，且用于博客展示的模型可能与Imagen/Vertex AI所用模型不同。

[原文](https://deepmind.google/blog/identifying-ai-generated-images-with-synthid)
