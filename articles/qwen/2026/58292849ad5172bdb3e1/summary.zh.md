---
article_id: 58292849ad5172bdb3e1
source_content_hash: 534dea072cc8c3d3926cecca492499d04db544e712c669817defe33bea5c2727
generated_at: '2026-12-16T12:53:51+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 534dea072cc8c3d3926c
source_anchor: Its visual generation component contains 32 Single-Stream DiT layers
  and 7B parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:50+00:00'
  source_content_hash: 534dea072cc8c3d3926cecca492499d04db544e712c669817defe33bea5c2727
  reading_scope: full_text
---

# Qwen-Image-2.1统一图像生成与编辑

博客介绍开源模型 Qwen-Image-2.1，其视觉生成组件含32层 Single-Stream DiT、70亿参数，统一文生图与图像编辑。混合粒度注意力对文本采用 token 级因果掩码、对图像采用块级掩码，并以 KV cache 复用降低多图编辑开销。模型原生生成和编辑透明图、从照片提取 RGBA 主体，支持最多10张参考图、圈选或独立蒙版局部编辑，以及人物和产品一致性、全景图、信息图和分镜任务。

**阅读价值：**适合评估单模型完成透明素材制作、多主体合成、虚拟试穿、局部修改和视觉叙事的工作流，也可参考其缓存静态输入以改善多图编辑推理效率的设计。

**证据与限制：**画质、质感和效率主张主要来自官方说明、示例及 Qwen-Image-Bench 图示，正文未给出完整评分、测试条件或独立复现结果，不能据此断定普遍优于其他模型。

[原文](https://qwen.ai/blog?id=qwen-image-2.1)
