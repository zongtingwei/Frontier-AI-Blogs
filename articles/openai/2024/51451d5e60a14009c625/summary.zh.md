---
article_id: 51451d5e60a14009c625
source_content_hash: 67c89827226a54e7ef3df62088f750471ab8ed1fba02dfc24a31366b7e4a9928
generated_at: '2026-11-13T07:36:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ce0501fb0e72f7
source_anchor: the new model can evaluate the likelihood that an image, in isolation
  or in conjunction with text
validation: schema, Chinese text, exact source anchor, source version
---

# 以全新多模态审核模型升级 Moderation API

文章介绍基于 GPT‑4o 的 omni-moderation-latest，将内容审核扩展到文本与图像，并新增两类仅支持文本的违法行为分类及经过校准的概率分数。官方报告称，在覆盖40种语言的内部评测中，多语言表现较前代提升42%，98%的受测语言有所改善；当时图像审核覆盖暴力、自伤和性内容相关的六个类别，API 向开发者免费提供，但受用量等级限速约束。

**阅读价值：**可供开发者设计图文审核流程、按风险类别设置阈值，并评估非英语内容审核的升级需求。

**证据与限制：**提升幅度来自官方内部评测，原文未充分说明指标与样本构成；图像支持不涵盖所有类别，尤其不包括 sexual/minors，不能视为完整的多模态安全覆盖。

[原文](https://openai.com/index/upgrading-the-moderation-api-with-our-new-multimodal-moderation-model)
