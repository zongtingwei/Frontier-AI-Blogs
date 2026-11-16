---
article_id: 8e1dde5621e77ed4aab0
source_content_hash: 002ebdc39d22051282428acfa88b35e140fdc9dc179d1acbcdc2818bf39b6f20
generated_at: '2026-11-16T11:31:18+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 002ebdc39d2205128242
source_anchor: she asks Gemini to draft detailed prompts for several different scenes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:17+00:00'
  source_content_hash: 002ebdc39d22051282428acfa88b35e140fdc9dc179d1acbcdc2818bf39b6f20
  reading_scope: full_text
---

# 用 Gemini 编写 Veo 提示词：纸艺短片的元提示实践

博客介绍 Google DeepMind 用户体验工程师 Anna Bortsova 的“元提示”方法：先让 Gemini 为多个场景编写详细提示词，再交给 Flow 或 Gemini 应用中的视频生成工具制作纸艺定格动画风格短片。她建议明确任务、时长和风格，限定纸张材质，描述希望引发的感受，并根据生成结果调整声音与纹理；文中以纸艺烧烤、火烈鸟和展开的蕨叶展示这一创作流程。

**阅读价值：**提供可复用的提示词设计流程，适合探索如何将简短创意扩展为包含材质、动作、声音和情绪要求的视频描述。

**证据与限制：**依据个人实验经验与精选作品，未提供对照测试、成功率或稳定复现证据；对视频和声音质量的评价属于创作者主观反馈。

[原文](https://blog.google/products-and-platforms/products/gemini/meta-prompting-veo-gemini-tips)
