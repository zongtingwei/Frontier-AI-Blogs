---
article_id: eb36e05ed6a1a63bd854
source_content_hash: 2c0cdc24405c9dfb36b59ce4557f99dd7a8e183c75eb54ab5611b573897cfc43
generated_at: '2026-11-24T06:25:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2c0cdc24405c9dfb36b5
source_anchor: the weights are published, so you download them and run them on your
  own hardware
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:25:32+00:00'
  source_content_hash: 2c0cdc24405c9dfb36b59ce4557f99dd7a8e183c75eb54ab5611b573897cfc43
  reading_scope: full_text
---

# CodeGemma Model Card：Gemma 开放模型家族官方概览

该页面为 Google DeepMind Gemma 开放模型家族的官方说明页，介绍权重公开发布、用户可在自有硬件上运行且数据不上传服务器。家族分为主线各代（Gemma 1 至 Gemma 4）与围绕每代的任务变体（嵌入、安全分类、工具调用等），变体由模型页指定基础代次。当前代 Gemma 4 包括 E2B、E4B（128K 上下文，面向移动设备与笔记本）、12B、26B A4B（4B 激活参数，256K 上下文）与 31B（256K 上下文）等规格；E2B、E4B 与 12B 原生支持音频输入，26B A4B 与 31B 以逐帧图像方式处理视频、不支持音频。早期版本仍受支持：Gemma 3n 面向端侧（E2B/E4B，支持文本、图像、音频输入）；Gemma 3 覆盖 270M 至 27B，支持文本或多模态输入；Gemma 2 有 2B/9B/27B，第一代 Gemma 有 2B/7B，各规格标注文本输入输出与目标平台。页面还给出选型建议：新手选当前代最小可用规格的指令微调版；有特定任务先查变体（EmbeddingGemma、ShieldGemma、FunctionGemma）再考虑自行微调核心模型；手机或边缘设备用 Gemma 3n 及 Gemma 4 E2B/E4B。许可方面，Gemma 4 采用 Apache 2.0 许可，同时需遵守 Gemma 使用条款、禁止用途政策与预期用途声明。

**阅读价值：**用于快速了解 Gemma 家族各代与变体的参数规模、输入输出模态、上下文长度与目标硬件，据此按硬件条件和任务类型（嵌入、安全标注、工具调用、端侧部署）选择模型，并确认许可与使用政策要求。

**证据与限制：**该页面为家族总览性介绍，仅列规格、平台与许可信息，不含训练数据、评测基准或性能结果等模型卡技术细节；原文标题为 CodeGemma Model Card 但正文内容是 Gemma 家族概览，未涉及 CodeGemma 具体说明。文末指向外部模型卡与版本页以获取完整信息。

[原文](https://ai.google.dev/gemma/docs/codegemma/model_card)
