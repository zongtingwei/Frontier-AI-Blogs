---
article_id: 5cd085900610be52dabd
source_content_hash: a80424a7650cc9d8d813a13fab14ee3a35e26ba669224edf6e5f41b867369759
generated_at: '2026-11-16T12:53:58+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: a80424a7650cc9d8d813
source_anchor: reduce analysis costs by up to 66% and token consumption by up to 88%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:57+00:00'
  source_content_hash: a80424a7650cc9d8d813a13fab14ee3a35e26ba669224edf6e5f41b867369759
  reading_scope: full_text
---

# Gemini 推出智能体式视频理解功能

博客宣布在 Gemini 3.7 Flash、3.6 Flash 和 3.5 Flash-Lite 上推出智能体式视频理解：模型不再以固定帧率整体处理视频，而是通过内部工具动态搜索、扫描和检查目标片段。官方基准显示分析成本最高降低66%、token 消耗最高降低88%、准确率最高提升7%，长视频场景收益最明显。该功能已在 Google AI Studio 和 Gemini Enterprise Agent Platform 上线，使用标准 token 定价，无额外功能费。

**阅读价值：**开发者可用 API 配置将 processing 设为 agentic，实现亚秒级片段检索、长视频检索、异常检测和计数等任务，显著降低长视频分析成本。

**证据与限制：**成本、token 与准确率数据来自 Google 在标准视频基准上的评测，属厂商自报结果；真实客户评价以图片形式呈现，内容细节无法从文本核验。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-agentic-video-in-gemini)
