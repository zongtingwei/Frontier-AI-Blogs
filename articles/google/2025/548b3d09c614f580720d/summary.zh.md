---
article_id: 548b3d09c614f580720d
source_content_hash: eb039b554f3d4127edbae8cbc68c9ea88336ee8ac4b5204fcaa8b5f33bc9f146
generated_at: '2026-11-16T11:07:22+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: eb039b554f3d4127edba
source_anchor: produce a total of 3,513 examples, which we are making publicly available
  today
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:22+00:00'
  source_content_hash: eb039b554f3d4127edbae8cbc68c9ea88336ee8ac4b5204fcaa8b5f33bc9f146
  reading_scope: full_text
---

# FACTS Benchmark Suite：系统评测大语言模型事实性

博客介绍 Google 与 Kaggle 联合发布的 FACTS Benchmark Suite，在原 FACTS Grounding 基准之外新增三个事实性基准：Parametric（无工具回答事实性问题）、Search（使用统一的网络搜索工具检索并综合信息）、Multimodal（基于图像的事实性问答），并更新为 Grounding v2。四项基准共3513个公开示例，另保留私有评测集，FACTS Score 为公私集合在四项基准上的平均准确率，由 Kaggle 托管排行榜。评测显示 Gemini 3 Pro 总分领先（68.8%），所有受评模型总分均低于70%。

**阅读价值：**可用于对比主流 LLM 在参数知识、搜索增强、多模态与 grounding 四类事实性任务上的表现；各基准公开集已在 Kaggle 开放，便于复现与后续研究。

**证据与限制：**评测侧重 Wikipedia 可答的事实型问题与短文本回答，榜单为发布时点的结果；私有集由 Kaggle 管理，方法细节见官方技术报告。

[原文](https://deepmind.google/blog/facts-benchmark-suite-systematically-evaluating-the-factuality-of-large-language-models)
