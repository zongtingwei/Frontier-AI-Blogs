---
article_id: c26c8d5a4e90c67829e9
source_content_hash: c8ffdbc4683779475588ae8b726495dffa81dc1136d182db00cf9180547a6140
generated_at: '2026-11-16T11:07:26+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: c8ffdbc4683779475588
source_anchor: trained on over 100,000 hours of data across more than 50 sign languages
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:26+00:00'
  source_content_hash: c8ffdbc4683779475588ae8b726495dffa81dc1136d182db00cf9180547a6140
  reading_scope: full_text
---

# 把手语 AI 交到用户手中：手语转文字模型 SL2T

Google 发布大规模多语言手语转文字（SL2T）模型，首次将手语 AI 带入消费产品：在 Pixel 11 的 Gboard 与 Live Transcribe 中支持美国手语（ASL）转英文的签写听写。模型在超过50种手语、10万小时以上数据上训练（约四分之一为 ASL），直接从姿态关键点序列翻译为文本，绕过中间 gloss 标注；为保护隐私，设备端 MediaPipe Holistic 提取关键点，原始视频不外传。在 FLEURS-ASL 基准上，SL2T 零样本达到 70 BLEURT，显著高于此前报告的分数。

**阅读价值：**无障碍产品开发者与手语研究者可了解端到端手语翻译的技术方案（关键点输入、无 gloss 直译、多语言联合训练）、隐私设计，以及 FLEURS-ASL 等基准的现状。

**证据与限制：**产品首发仅限 Pixel 11 上的 ASL 到英文；基准测试高分不保证真实场景可用性，博客自述仍有罕见手语、快速指拼（如 prey 误译为 grey）、被动结构与分类词等错误；更多设备与语言待后续推出。

[原文](https://deepmind.google/blog/putting-sign-language-ai-into-users-hands)
