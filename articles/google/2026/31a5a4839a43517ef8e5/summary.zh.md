---
article_id: 31a5a4839a43517ef8e5
source_content_hash: ebd107b671ec04dcd7627d3024020787be79666c0bfc313cafcf91bdf88e748c
generated_at: '2026-11-16T12:48:02+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ebd107b671ec04dcd762
source_anchor: computer use is now integrated natively in the main Gemini Flash model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:02+00:00'
  source_content_hash: ebd107b671ec04dcd7627d3024020787be79666c0bfc313cafcf91bdf88e748c
  reading_scope: full_text
---

# Gemini 3.5 Flash 内置计算机使用能力

博客宣布 computer use 从独立的 Gemini 2.5 模型整合为 Gemini 3.5 Flash 的内置工具，使开发者能构建在浏览器、移动和桌面环境中看、推理并操作的智能体，适用于长时程企业自动化如持续软件测试。提供针对提示注入的对抗训练，以及两项可选企业防护：敏感/不可逆操作需用户确认、检测到间接注入时自动停止任务。当时可通过 Gemini API 和 Gemini Enterprise Agent Platform 使用，并提供 Browserbase 演示环境与参考实现。

**阅读价值：**为构建跨浏览器/桌面自动化智能体的开发者提供 API 入口、安全最佳实践文档与开源参考实现的具体链接。

**证据与限制：**博客未给出 OSWorld 等基准的具体分数；安全防护为厂商提供的缓解措施，官方仍建议结合沙箱、人在环验证与访问控制。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-computer-use-gemini-3-5-flash)
