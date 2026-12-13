---
article_id: 9bf6ddc329075d0e1e71
source_content_hash: bec3f0ad09ae77870f8e2ea8101dcd55b37178aed610b8fa18f7716dda400cd2
generated_at: '2026-12-13T12:36:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bec3f0ad09ae77870f8e
source_anchor: we found much higher corresponding neural activity than when we told
  the model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:53+00:00'
  source_content_hash: bec3f0ad09ae77870f8e2ea8101dcd55b37178aed610b8fa18f7716dda400cd2
  reading_scope: full_text
---

# 大语言模型内省迹象的实验研究：概念注入检测与内部状态控制

Anthropic 用“概念注入”方法测试 Claude 模型的内省能力：将已知含义的激活向量注入模型后，模型能在提及该概念之前先报告检测到异常内部状态，Opus 4.1 成功率仅约 20%。其他实验显示模型会依据先前内部“意图”判断预填充输出是否出自自身，并能按指令或激励调节对应概念的内部表征。博客介绍当时测试中 Opus 4 与 4.1 表现最好，且 post-training 显著影响内省表现。

**阅读价值：**了解如何用激活向量注入将模型自我报告与其真实内部状态对比，以区分真实内省与编造回答；可用于理解模型透明度研究的实验设计与局限。

**证据与限制：**内省能力高度不可靠且依赖注入强度，多数情况下模型失败；机制解释仍属推测，概念向量的含义无法完全确定；实验为人工场景，结果不能证明模型具有意识。

[原文](https://www.anthropic.com/research/introspection)
