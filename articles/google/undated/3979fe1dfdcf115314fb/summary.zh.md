---
article_id: 3979fe1dfdcf115314fb
source_content_hash: 95a92c2fda23a7fb2f5ed0fdd867625ea71cec356e26e6d20fdc05edfc45e9d9
generated_at: '2026-11-16T15:49:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 95a92c2fda23a7fb2f5e
source_anchor: Imagen 4 is a latent diffusion model that generates high quality images
  from text
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:10+00:00'
  source_content_hash: 95a92c2fda23a7fb2f5ed0fdd867625ea71cec356e26e6d20fdc05edfc45e9d9
  reading_scope: full_text
---

# Imagen 4 模型卡：潜在扩散文生图模型的报告

报告介绍 Imagen 4 是一个基于潜在扩散的文生图模型，接受自然语言文本或图像输入，生成高质量图像，在照片级构图、拼写与排版、指令遵循以及色彩、纹理和细节方面较前代 Imagen 模型有提升。训练数据为图像、文本及相关标注的大规模数据集，经过安全与质量过滤、去除 AI 生成图像、去重、Gemini 模型生成合成描述及过滤不安全描述和个人信息等处理，训练在 Google TPU 上用 JAX 完成。评测采用 GenAI-Bench 人类评估（总体偏好、提示-图像对齐、视觉吸引力）与自动指标，报告称其总体偏好 Elo 分数处于较高水平；延迟测量基于 API、UI 或第三方估计，中位数方式统计，且会随负载和位置显著变化。报告指出数值推理、尺度关系、组合短语和动作类提示对所有模型仍然困难。安全方面包括开发评估、独立团队内容安全与儿童安全评估、红队测试及 RSC 发布审查，缓解措施含训练前后过滤和 SynthID 水印。

**阅读价值：**可用于了解 Imagen 4 当时的架构、数据处理流程、评测方法（含延迟测量方式）和已知能力短板，为对比文生图模型或评估其在具体应用中的适用性提供依据。

**证据与限制：**报告发布于2025年5月20日，描述当时状态；Elo 与偏好结果来自 GenAI-Bench 人类评估，延迟测量方式不一致且波动大；训练数据集具体构成未公开；产品整合后的系统级测试当时尚未完成。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf)
