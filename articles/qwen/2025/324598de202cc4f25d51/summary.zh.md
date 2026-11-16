---
article_id: 324598de202cc4f25d51
source_content_hash: e68d29b4407995730015aceb20aaad9197c73bb81412365f190fc04987d92e75
generated_at: '2026-11-16T08:43:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e68d29b4407995730015
source_anchor: decomposing an image into multiple RGBA layers. This layered representation
  unlocks inherent editability
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:36+00:00'
  source_content_hash: e68d29b4407995730015aceb20aaad9197c73bb81412365f190fc04987d92e75
  reading_scope: full_text
---

# Qwen-Image-Layered：将图像分解为RGBA图层以实现可编辑性

博客介绍 Qwen-Image-Layered，一个可将输入图像分解为多个RGBA图层的模型。各图层可独立操作，博客展示的示例包括改色、人物替换、文字修改、删对象、无失真缩放和移动对象等编辑。模型支持可变层数分解（如3层或8层），且任一图层可递归继续分解。

**阅读价值：**了解通过图层分解实现图像编辑的思路与官方展示的改色、替换、缩放、移动等具体应用场景，以及arXiv论文（2512.15603）入口，便于评估是否适合图像编辑相关项目。

**证据与限制：**效果均来自博客官方示例图，未提供量化评测数据；层数选择、编辑质量和适用图像类型等限制原文未说明。

[原文](https://qwen.ai/blog?id=qwen-image-layered)
