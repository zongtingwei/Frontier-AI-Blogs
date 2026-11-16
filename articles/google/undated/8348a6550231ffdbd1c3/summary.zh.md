---
article_id: 8348a6550231ffdbd1c3
source_content_hash: 772893ade04ff583dceeccc6fd21e11eb40407d91ab855eb7a8c3fc4ab87105d
generated_at: '2026-11-16T15:48:21+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 772893ade04ff583dcee
source_anchor: 'Gemini 2.5 Flash is Google''s first fully

  hybrid reasoning model, giving developers the ability to turn a model''s thinking
  on or off'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:21+00:00'
  source_content_hash: 772893ade04ff583dceeccc6fd21e11eb40407d91ab855eb7a8c3fc4ab87105d
  reading_scope: full_text
---

# Gemini 2.5 Flash 与 Gemini 2.5 Flash Image 模型卡

该报告介绍 Gemini 2.5 Flash 及其原生图像（Gemini 2.5 Flash Image）和音频（Gemini 2.5 Flash Audio）能力。Gemini 2.5 Flash 是 Google 首个完全混合推理模型，开发者可开关思考模式并设置思考预算以权衡质量、成本和延迟；架构为稀疏混合专家（MoE）Transformer，支持文本、图像、音频、视频输入，上下文窗口 1M token，文本输出 64K token，图像和音频输出各 32K token。预训练数据涵盖公开网页、代码、图像、音频和视频，后训练使用经审核的指令微调、人类偏好与工具使用数据；训练基于 TPU，使用 JAX 和 ML Pathways。评测方面，2025 年 9 月预览版在 GPQA diamond 单次尝试达 80.8%，AIME 2025 达 75.6%，LiveCodeBench v5 达 71.7%，SWE-Bench Verified 达 54.0%；非 Gemini 模型分数来自厂商自报，脚手架和设置不同。Gemini 2.5 Flash Image 截至 2025 年 8 月 25 日在 LMArena 的文本生成图像和图像编辑榜排名第一，报告还列出与 Imagen 4 Ultra、GPT Image 1 等对比的偏好与编辑分数。安全性方面，报告列出训练期与部署期评测、人类与自动化红队测试和保障评估；相对 Gemini 2.0 Flash，指令遵循自动化评测提升约 28%-30%，主要安全局限为语气偶显说教。知识截止日期为 2025 年 1 月。

**阅读价值：**用于查阅 Gemini 2.5 Flash 系列的官方输入输出规格、架构与训练概况、各基准分数及对比方法说明；开发者可据此判断其适用于需要低成本思考、综合能力和代理式工具调用的场景，并了解图像生成与编辑、语音代理等原生能力的官方评测结果和已知局限。

**证据与限制：**文本评测仅针对 Gemini 2.5 Flash；非 Gemini 模型结果为厂商自报，脚手架与推理设置不一致，结果不完全可比；评测流程较此前模型卡有更新（如改用 8-needle MRCR v2 和 SimpleQA Verified），跨模型卡分数不可直接比较；报告为 2025 年 12 月版本，反映当时状态。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Flash-Model-Card.pdf)
