---
article_id: 5c23ded82a4a97b2b1a4
source_content_hash: 9733c2cfa0e2665358034217264b9b849b8fd67a82a59260874f948e239b6297
generated_at: '2026-11-16T15:48:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9733c2cfa0e266535803
source_anchor: Veo 3.1 Lite T2V achieved 54.6% overall win-rate across 1000 prompts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:47+00:00'
  source_content_hash: 9733c2cfa0e2665358034217264b9b849b8fd67a82a59260874f948e239b6297
  reading_scope: full_text
---

# Veo 3.1 Lite 模型卡：视频生成系统技术报告

报告介绍 Veo 3.1 Lite，是 Veo 3 系列新增的视频生成系统，可依据文本提示或输入图像合成带音频的高分辨率视频。该模型基于 Veo 3，其架构、训练数据、数据处理、硬件与软件信息均沿用 Veo 3 模型卡，本卡未单独展开。模型通过 Gemini API、Gemini AI Studio、Google Cloud / Vertex AI、Google Flow 和 Google Workspace 渠道以 API 形式分发。评测方面，报告将 Veo 3.1 Lite 与 Veo 3.1 Fast 在文生视频（T2V）和图生视频（I2V）两种任务上对比：T2V 在 1000 条提示上取得 54.6% 的总体胜率，I2V 在 646 条提示上取得 47.2% 的总体胜率。安全方面，报告称基于安全评测未发现 Veo 3.1 Lite 相比 Veo 3.1 出现安全回退。模型的预期用途、已知局限与可接受使用政策均指向 Veo 3 模型卡。

**阅读价值：**开发者可通过本报告快速了解 Veo 3.1 Lite 的输入输出形态、分发渠道及其与 Veo 3.1 Fast 的胜率对比结果，用于判断是否采用该 API 生成带音频的高分辨率视频；详细架构、数据和局限需查阅 Veo 3 模型卡。

**证据与限制：**报告架构、训练数据、已知局限等内容均转引 Veo 3 模型卡，本卡未提供独立细节；评测仅给出与 Veo 3.1 Fast 对比的胜率，未说明评测方法、人员或维度细节，也非绝对性能指标；安全结论为开发者自报的安全评测结果。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-1-Lite-Model-Card.pdf)
