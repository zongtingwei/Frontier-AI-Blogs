---
article_id: 4b66440b82d48a22d0e1
source_content_hash: ca0179544f9436f3006e3863297468135785fa19c75658f5a7cdf551ad6699fe
generated_at: '2026-11-16T11:22:31+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ca0179544f9436f3006e
source_anchor: the 12B TranslateGemma model outperforms the Gemma 3 27B baseline as
  measured using MetricX
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:30+00:00'
  source_content_hash: ca0179544f9436f3006e3863297468135785fa19c75658f5a7cdf551ad6699fe
  reading_scope: full_text
---

# TranslateGemma：基于 Gemma 3 的开放翻译模型系列

博客介绍基于 Gemma 3 的 TranslateGemma，提供 4B、12B、27B 三种规模，通过人工与 Gemini 合成平行文本进行监督微调，再以多种奖励模型引导强化学习。官方报告，在覆盖55种语言的 WMT24++ 测试中，12B 模型的 MetricX 表现超过 Gemma 3 27B 基线，各语言错误率均下降；Vistra 测试也显示图像内文字翻译有所改善。

**阅读价值：**可作为按移动端、消费级笔记本和云端算力选择翻译模型的参考，也可用于特定语言对或低资源语言的进一步微调研究。

**证据与限制：**结果来自官方基准评测，不能直接代表所有实际翻译场景。额外训练的近500个语言对尚无确认的评测指标；图像翻译改善是在未进行专门多模态微调的条件下报告的。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/translategemma)
