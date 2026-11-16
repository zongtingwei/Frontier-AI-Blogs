---
article_id: c62520a4d13d03f39ae8
source_content_hash: 0ea57d4d2be36a32b5a11dd718eecbdd67ed262905a2bbc8ba1cee11231a2fc0
generated_at: '2026-11-16T11:22:49+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 0ea57d4d2be36a32b5a1
source_anchor: Jump To and Extend only work with Veo 2, and we’re working
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:48+00:00'
  source_content_hash: 0ea57d4d2be36a32b5a11dd718eecbdd67ed262905a2bbc8ba1cee11231a2fc0
  reading_scope: full_text
---

# Flow 视频制作入门：提示词、参考素材与镜头衔接

博客给出 Flow 的五项制作建议：细化主体动作、镜头、场景光线、风格与音频提示，用 Gemini 辅助改写，并在多段提示词中重复关键细节。角色、物体或风格参考可通过 Imagen 生成或上传，每条提示词最多加入三个；Frames to Video 用图像设定画面，Scenebuilder 则组合片段并通过 Jump To、Extend 转场或续接动作。官方报告自5月上线以来已生成超过3500万条视频。

**阅读价值：**可据此设计从提示词、参考素材到分镜组装的工作流程，并明确哪些细节需要重复描述，以帮助维持跨镜头的角色与场景一致性。

**证据与限制：**当时 Ingredients to Video、Jump To 和 Extend 仅支持 Veo 2；Veo 3 音频仍属实验功能，对白超出8秒片段容量或涉及未成年人时较难生成。视频总量是官方使用统计，不是质量评测。

[原文](https://blog.google/innovation-and-ai/products/flow-video-tips)
