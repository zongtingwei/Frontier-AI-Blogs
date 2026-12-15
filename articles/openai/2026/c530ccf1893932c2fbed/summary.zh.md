---
article_id: c530ccf1893932c2fbed
source_content_hash: 0a11fc93d68733a2899f6bcd83ecfaecc12ea191b61906e905aa9b02ae007f48
generated_at: '2026-12-15T03:53:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0a11fc93d68733a2899f
source_anchor: scores higher than both Gemini 4 Neon and Claude Fable 5.2, at one-tenth
  of Fable’s cost per task
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:53:11+00:00'
  source_content_hash: 0a11fc93d68733a2899f6bcd83ecfaecc12ea191b61906e905aa9b02ae007f48
  reading_scope: full_text
---

# GPT-6.3 Astra 发布：音视频理解、持久模式与工程能力

OpenAI 官方介绍 GPT-6.3 Astra，称其为面向编码、视觉设计与专业工作的旗舰模型。模型首次直接以 token 方式处理声音与视频，可感知语气、背景音与画面运动，并支持将视频帧编码压缩以更快分析。新引入的 persistent mode 允许模型对单个请求独立工作数小时甚至超过一天；官方报告在困难数学研究问题上从 max effort 的 67.3% 升至 78.5%，KernelGen 1P 从 60.8% 升至 76.5%。API 价格与 GPT-6.2 Astra 相同，ChatGPT Plus/Pro/Business 用户用量提升 3 倍，API 标准与快速模式速度提升 25%。

**阅读价值：**可用于了解该模型在 Terminal-Bench 4.1（67.3%）、Vals Code Migration（89.6%）等基准上的官方自报成绩与成本对比，以及音视频理解、persistent mode 和定价、可用范围的发布细节。

**证据与限制：**所有基准成绩、成本与用户偏好对比均为 OpenAI 自报或早期测试者反馈，部分对比对象为内部评估，未经独立复现；物理工程、金融与法律等能力描述为官方定性表述，缺乏可验证的第三方评测细节。

[原文](https://openai.com/index/introducing-gpt-6-3-astra)
