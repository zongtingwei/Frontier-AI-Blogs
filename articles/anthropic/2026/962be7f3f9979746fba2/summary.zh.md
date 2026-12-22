---
article_id: 962be7f3f9979746fba2
source_content_hash: fe67d3dfcbaf991dbff7eb9adb529f74398d6da57684e9e59cc4b235c185a5e3
generated_at: '2026-12-22T05:57:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fe67d3dfcbaf991dbff7
source_anchor: Each summary arrives when its thinking block finishes, and response
  text still streams.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:57:00+00:00'
  source_content_hash: fe67d3dfcbaf991dbff7eb9adb529f74398d6da57684e9e59cc4b235c185a5e3
  reading_scope: full_text
---

# Claude Opus 5.6 与 Sonnet 5.6 思考摘要不再流式输出

更新日志介绍 Claude Opus 5.6 和 Claude Sonnet 5.6 上的思考摘要不再流式传输，每个摘要在对应思考块完成后一次性返回，正文文本仍照常流式输出。如应用依赖流式思考显示进度，可改用流式 token 计数（beta）。更早的模型不受影响。

**阅读价值：**帮助依赖流式思考摘要的应用开发者了解行为变化，并按提示改用流式 token 计数（beta）或调整进度展示逻辑。

**证据与限制：**仅为简短的官方变更说明，未说明变更原因，也未提供实现细节；token 计数功能标注为 beta。

[原文](https://claude.com/changelog/thinking-summaries-no-longer-stream)
