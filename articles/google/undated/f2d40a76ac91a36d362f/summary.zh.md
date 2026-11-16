---
article_id: f2d40a76ac91a36d362f
source_content_hash: 4b893bd07bfe4f5405af41e903d62cd8d15d5d36c3fa9ad63f6a91ba61336dbc
generated_at: '2026-11-16T15:47:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4b893bd07bfe4f5405af
source_anchor: Veo 3 achieved state-of-the-art results in head-to-head comparisons
  of outputs by human raters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:05+00:00'
  source_content_hash: 4b893bd07bfe4f5405af41e903d62cd8d15d5d36c3fa9ad63f6a91ba61336dbc
  reading_scope: full_text
---

# Veo 3 模型卡：文生视频与音频生成系统技术报告

该报告介绍 Veo 3，一个可从文本提示或输入图像生成带音频的高分辨率视频的生成系统。架构基于 latent diffusion，扩散过程作用于时间性音频潜变量与时空视频潜变量；训练数据为音频、视频和图像，用多个 Gemini 模型以不同详细程度标注文本描述，并过滤不安全内容、个人信息及语义去重；训练硬件为 Google TPU，软件为 JAX 与 ML Pathways。评测使用 Meta 的 MovieGenBench（视频 1,003 条、视频+音频 527 条提示）与 Meta MovieGen、Kling 2.0、Minimax、Sora Turbo 等模型对比，另在 VBench I2V（355 个图像+文本对）上评测图像转视频能力，与 Runway Gen-4、Kling 2.0 (Pro) 等比较。结果显示 Veo 3 在人类评估者的对比偏好中取得最优，尤其在整体偏好和指令遵循方面领先。报告还说明安全评估流程、SynthID 水印等缓解措施及使用政策限制。

**阅读价值：**开发者可通过报告了解 Veo 3 的输入输出形式、架构与训练数据处理方式、与主要竞品的评测设置和结果，以及已知局限（复杂场景一致性仍具挑战）和禁止用途清单，便于评估适用场景与合规边界。

**证据与限制：**评测结果基于 Meta 公开的 MovieGenBench 与 VBench I2V 基准及人类评估者偏好，反映报告发布时（2025 年 5 月发布、2026 年 1 月更新）的对比情况；报告未给出训练数据规模、计算量或具体量化评分。偏差测试提示未指定种族时模型倾向生成较浅肤色，并存在语义偏差风险；自复制、工具使用与网络安全风险证据较少，CBRNE 领域能力有限。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-Model-Card.pdf)
