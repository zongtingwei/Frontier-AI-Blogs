---
article_id: 44827a16f49e65ba8fb3
source_content_hash: cc9d835208ea2157d5fcd8e204802c22660cf6fc9ea481c98e3a10ad524af461
generated_at: '2026-11-16T12:48:18+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: cc9d835208ea2157d5fc
source_anchor: built on Gemini 2.5 Pro’s visual understanding and reasoning capabilities
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:18+00:00'
  source_content_hash: cc9d835208ea2157d5fcd8e204802c22660cf6fc9ea481c98e3a10ad524af461
  reading_scope: full_text
---

# Gemini 2.5 Computer Use 模型发布：代理直接操作图形界面

谷歌发布基于 Gemini 2.5 Pro 视觉理解与推理能力的专用模型 Gemini 2.5 Computer Use，使代理能像人一样点击、输入、滚动来操作网页和应用的图形界面。模型通过 Gemini API 的 computer_use 工具在截图—动作循环中运行，支持登录后操作和端用户确认机制。官方报告称其在 Online-Mind2Web、WebVoyager、AndroidWorld 等基准上优于领先替代方案且延迟更低（约70%以上准确率、约225秒延迟），主要针对浏览器优化，移动 UI 也表现良好，尚不优化桌面系统级控制。

**阅读价值：**了解构建 UI 操作代理的循环架构、支持的动作列表、安全控制（每步安全服务和系统指令），以及通过 Google AI Studio 和 Vertex AI 上手的方法。

**证据与限制：**基准数字部分为自报结果，部分来自 Browserbase 和谷歌自测；模型主要针对浏览器优化，桌面 OS 级控制尚未优化，发布时为公开预览。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-computer-use-model)
