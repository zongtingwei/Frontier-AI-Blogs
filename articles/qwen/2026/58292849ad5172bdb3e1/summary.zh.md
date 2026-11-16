---
article_id: 58292849ad5172bdb3e1
source_content_hash: f3c8ec221d2b2b8bce5274cb01b0d31d49daf82ca56fec99460976f7a6bccc51
generated_at: '2026-11-16T07:17:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f3c8ec221d2b2b8bce52
source_anchor: unifies text-to-image generation and image editing in a single model,
  with just
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:17:39+00:00'
  source_content_hash: f3c8ec221d2b2b8bce5274cb01b0d31d49daf82ca56fec99460976f7a6bccc51
  reading_scope: full_text
---

# Qwen-Image-2.1 发布：紧凑高效且统一的图像生成与编辑模型

博客介绍开源图像模型 Qwen-Image-2.1，将文生图与图像编辑统一在一个模型中，视觉生成组件仅 7B 参数，包含 32 层 Single-Stream DiT。新版本支持原生透明图像的生成、编辑与从照片提取 RGBA 主体，并引入混合粒度注意力架构与 KV cache 复用以提升推理效率。编辑能力支持最多 10 张参考图、圆形/涂绘/独立掩码的局部编辑，并改进人像身份与产品一致性保持，以及文字渲染和人像光照等画质。

**阅读价值：**了解该模型在透明图层处理、多参考图合成（如群像、虚拟试穿、室内布置）和局部编辑上的具体功能与示例，可用于评估其在设计素材制作、电商展示和视觉叙事等场景的适用性；模型权重发布在 GitHub、Hugging Face 和 ModelScope。

**证据与限制：**内容为官方博客自述，性能对比引用 Qwen-Image-Bench 评测，未提供第三方验证；编辑示例为官方精选，实际效果因任务而异；博客未给出详细的定量评测数据与推理耗时数字。

[原文](https://qwen.ai/blog?id=qwen-image-2.1)
