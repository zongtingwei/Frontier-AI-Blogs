---
article_id: ef204f120a474233f3b1
source_content_hash: 453706ecd5dd9b244206fcc3d28c810b71f54488bef34bc74d3c7bf2366f411d
generated_at: '2026-11-16T15:47:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 453706ecd5dd9b244206
source_anchor: "We cannot rule out that Gemini 4 Argon has reached this CCL for biological\n\
  \      information risk"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:14+00:00'
  source_content_hash: 453706ecd5dd9b244206fcc3d28c810b71f54488bef34bc74d3c7bf2366f411d
  reading_scope: full_text
---

# Gemini 4 Argon 模型卡：架构、评测与前沿安全评估

报告介绍 Gemini 4 Argon：基于稀疏混合专家（MoE）Transformer 的原生多模态推理模型，支持文本、图像、音频、视频输入，输入输出合计上下文最长 1M token，在 Google TPU 上用 JAX 和 ML Pathways 训练，训练数据含公开网页、代码、许可数据、用户数据和合成数据，经去重、安全与质量过滤。模型定位为面向软件工程、法律金融等企业知识和网络安全防御的前沿模型，知识截止 2026 年 3 月。评测覆盖代理式编码、ML 工程、计算机使用、多模态、长上下文与网络安全。安全方面，内部自动化评测显示相对 Gemini 3.1 Pro 多模态内容安全提升（Image-to-Text -9.29pp，越低越好）、无正当理由拒答减少 9.60pp、拒绝语气改善 5.50pp；专家红队与儿童安全达到发布门槛。前沿安全框架（2026 年 4 月）评估中，CBRN 生物、网络安全与隐匿/情境感知三项阈值均“无法排除已达到”，官方以安全案例和缓解措施将残余风险评估为低于阈值；有害操纵与 ML R&D 相关 CCL 判定未达到。

**阅读价值：**了解 Gemini 4 Argon 当时的架构、训练数据与处理方式、发布渠道、已知限制（幻觉、偶发超时、知识截止），以及各项自动化安全评测数值和 FSF 前沿能力阈值的官方判定结论，可用于模型选型与风险评估参考。

**证据与限制：**评测结果为 Google 自报，主要基于自动化评测而非人工或红队评测，且因评测方法改进与此前模型卡结果不直接可比；基准具体分数在报告中以图表呈现但本页未含数值；“无法排除达到 CCL”的结论依赖官方安全案例与缓解措施；产品与政策表述反映 2026 年 10 月报告时点。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Argon-Model-Card.pdf)
