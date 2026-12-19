---
article_id: 7aca3d600e3a8bd1e6e2
source_content_hash: 2240bf1ee5af7f36e63fd371255527cc833d5e77479d36c71629ae9eb5475b2b
generated_at: '2026-12-19T06:55:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2240bf1ee5af7f36e63f
source_anchor: We present Qwen-Image, an image generation foundation model in the
  Qwen series
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:55:25+00:00'
  source_content_hash: 2240bf1ee5af7f36e63fd371255527cc833d5e77479d36c71629ae9eb5475b2b
  reading_scope: full_text
---

# Qwen-Image 技术报告：图像生成基础模型

报告介绍 Qwen-Image，一个 Qwen 系列的图像生成基础模型，重点提升复杂文字渲染与精确图像编辑。架构上采用双流 MMDiT（20B 参数），以 Qwen2.5-VL（7B）作为条件编码器提取语义特征，VAE（编码器 54M、解码器 73M，单编码器双解码器设计）保留视觉细节，并提出 MSRoPE 多模态位置编码，将文本沿图像对角线编码以支持分辨率扩展与图文对齐。数据方面收集数十亿图文对，分为 Nature（约55%）、Design（约27%）、People（约13%）与 Synthetic（约5%）四类，采用七阶段渐进过滤，并通过纯渲染、组合渲染与复杂模板渲染三种策略合成文字数据。训练采用 flow matching 目标，从 256p 渐进到 1328p 多分辨率课程学习，后训练用 DPO 与 GRPO 强化学习；工程上使用 Producer-Consumer 框架与 Megatron 混合并行。评测显示：DPG 总分 88.32，GenEval RL 后达 0.91，LongText-Bench 中文 0.946，自建 ChineseWord 基准上中文渲染总体准确率 58.30，明显高于 Seedream 3.0（33.05）和 GPT Image 1 [High]（36.14）；图像编辑在 GEdit-Bench 中英双榜均居首位（英文 Overall 7.56，中文 7.52）。在 AI Arena 平台上为排名第三的模型，与领先闭源模型相差约30 Elo。

**阅读价值：**为理解大规模图像生成模型的文字渲染训练路线（数据管线、课程学习、多任务编辑训练）、MSRoPE 位置编码设计以及 DPO/GRPO 用于 flow matching 模型的方法提供完整技术细节，可用于图像生成模型研发和评测基准设计参考。

**证据与限制：**评测结果多为报告自报或基于 GPT-4.1 等自动评分，人工评测限于约 5000 提示和 200 余位评估者；ChineseWord 为报告自建基准，第三方验证有限；深度估计等理解任务未超越专用判别式模型；报告未披露训练数据来源细节与完整许可证信息。

[原文](https://arxiv.org/pdf/2508.02324)
