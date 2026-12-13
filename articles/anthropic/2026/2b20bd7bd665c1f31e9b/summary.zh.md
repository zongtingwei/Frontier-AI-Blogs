---
article_id: 2b20bd7bd665c1f31e9b
source_content_hash: 55e8a8e8034f97161502f35642b3ecf20b7b7c52a803227c335f7b36c6fd9577
generated_at: '2026-12-13T12:35:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 55e8a8e8034f97161502
source_anchor: always downscale your screenshots to fit within these limits before
  sending them to the API
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:20+00:00'
  source_content_hash: 55e8a8e8034f97161502f35642b3ecf20b7b7c52a803227c335f7b36c6fd9577
  reading_scope: full_text
---

# Claude 计算机与浏览器使用最佳实践指南

这篇官方博客面向开发者，介绍 Claude 4.6 系列（Opus 4.6、Sonnet 4.6、Haiku 4.5）与 Opus 4.7 的计算机和浏览器使用集成实践。核心要点包括：在发送截图前先降采样以适配 API 图像限制（4.6 系列最长边 1568 像素、1.15 兆像素；Opus 4.7 为 2576 像素、3.75 兆像素），推荐从 1280x720（Opus 4.7 建议 1080p）起步；将文本指令放在图像之前以提升点击准确率；按模型给出思考力度建议（4.6 系列推荐 medium，Opus 4.7 推荐 high）。博客还覆盖缓存断点与批量裁剪截图的上下文管理、服务端压缩（beta）、prompt 注入分类器防御、batch tools 与 advisor 工具等实验性模式，以及通过录制演示（Teach Mode）提升可靠性的方法。

**阅读价值：**开发者可据此正确配置截图分辨率与坐标缩放、诊断点击偏移问题（博客提供症状-原因对照表与可运行的 Python 代码）、设计长会话的上下文与缓存策略，并选用合适的模型与思考力度组合；配套的 demo 实现已发布于 GitHub 的 claude-quickstarts 仓库。

**证据与限制：**建议基于 Anthropic 内部实验（含 OSWorld Verified 基准测试），博客声明会随新模型和技术的出现而更新；prompt 注入分类器仅对官方 computer_20251124 工具默认生效，自定义工具暂不覆盖（可填写意向表）；batch tools 与 advisor tool 属实验性功能，非普遍推荐；屏幕坐标缩放比例按官方当时的 API 限制描述，后续版本可能调整。

[原文](https://claude.com/resources/articles/best-practices-for-computer-and-browser-use-with-claude)
