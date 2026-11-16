---
article_id: 3597456ad63916f84e80
source_content_hash: e9ded1ca6e685ad14651a5116e896bc0f879a589afc2efcfaf65feaa59db2688
generated_at: '2026-11-16T11:21:18+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: e9ded1ca6e685ad14651
source_anchor: Extract uses this mapping to convert the extracted polygon shape from
  pixels to precise geographical coordinates
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:17+00:00'
  source_content_hash: e9ded1ca6e685ad14651a5116e896bc0f879a589afc2efcfaf65feaa59db2688
  reading_scope: full_text
---

# 英国Extract利用Gemini将规划文件转为地理结构化数据

博客介绍英国政府i.AI团队通过Vertex AI使用Gemini构建Extract，将规划文件中的文字、手写注释和模糊地图转为结构化数据。系统结合OpenCV、Segment Anything等提取边界，再利用Ordnance Survey地图和LoFTR匹配完成地理配准，将像素转为地理坐标。英国政府称文件转换可从人工最多两小时缩短至40秒；当时在四个地方议会测试，计划于2026年春向所有地方议会开放。

**阅读价值：**为历史地图和行政档案数字化提供多模态模型与视觉工具协作的参考流程，尤其适合了解边界提取、地图配准和地理坐标转换的衔接。

**证据与限制：**40秒是政府报告的文件转换时间，不是完整规划审批耗时，博客未提供准确率或独立评测。全国开放属于当时计划；文末医疗、教育和警务效益数字来自另行引用的潜力预测，并非Extract的实测成果。

[原文](https://blog.google/innovation-and-ai/products/uk-government-harnesses-gemini-to-support-faster-planning-decisions)
