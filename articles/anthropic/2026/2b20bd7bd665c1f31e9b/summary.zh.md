---
article_id: 2b20bd7bd665c1f31e9b
source_content_hash: e7b23ac2e049ef65ee3a625eb969bc6a4ab95c31418df44f9f130cdf7cb1a7cc
generated_at: '2026-11-13T06:57:58+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 981f46b368a80c
source_anchor: always downscale your screenshots to fit within these limits before
  sending them to the API.
validation: schema, Chinese text, exact source anchor, source version
---

# Claude 电脑与浏览器操作集成最佳实践

文章围绕截图缩放、坐标映射、推理强度、安全防护和上下文管理，整理 Claude 电脑与浏览器操作的集成经验。建议按模型图像上限预缩放截图，保持显示尺寸与点击坐标一致，并用缩放或键盘处理小目标；长任务结合缓存、批量移除旧截图和历史摘要控制成本。文中还介绍提示注入分类器、人工确认、示范录制，以及仍属实验性的批量动作和顾问工具。

**阅读价值：**适合排查点击偏移、长任务上下文膨胀及成本问题，也为区分截图管线错误、模型判断错误和安全防护缺口提供具体方法。

**证据与限制：**建议基于官方内部实验，适用于文中列出的模型版本；不同版本的分辨率与推理强度建议不能混用，分类器不构成完整防护，实验性模式需按任务验证。

[原文](https://claude.com/resources/articles/best-practices-for-computer-and-browser-use-with-claude)
