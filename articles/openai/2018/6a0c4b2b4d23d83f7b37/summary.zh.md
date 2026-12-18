---
article_id: 6a0c4b2b4d23d83f7b37
source_content_hash: d5581a8d8ceabffb8086295f5071e6577c14850ea61e819bea0d88346ce15062
generated_at: '2026-12-18T01:57:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d5581a8d8ceabffb8086
source_anchor: the amount of compute used in the largest AI training runs has been
  increasing exponentially with a 3.4-month doubling time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:22+00:00'
  source_content_hash: d5581a8d8ceabffb8086295f5071e6577c14850ea61e819bea0d88346ce15062
  reading_scope: full_text
---

# AI and Compute：AI训练算力增长趋势分析

博客介绍一项分析：自2012年以来，最大规模AI训练所用的算力以约3.4个月的倍增时间指数增长，六年间增长超过300,000倍，远超摩尔定律的约2年倍增周期。作者将训练单个模型所消耗的算力（以pfs-day计）作为衡量指标，并划分出2012年前后的不同发展阶段：2012年前大体符合摩尔定律，之后则显著超越宏观趋势。增长主要由并行使用更多芯片的算法手段（如大batch、architecture search）及GPU/TPU等专用硬件推动。

**阅读价值：**可用作理解AI进展中算力这一可量化因素的参考框架，了解按算力划分的历史阶段划分（1959-2012年与2012年后）、统计口径（如将加法和乘法各计一次操作、不计数值精度）以及趋势延续的经济与硬件条件。

**证据与限制：**分析仅覆盖算力能力，不衡量算法创新和数据；2012年前数据点因历史架构差异和论文记载不全，仅为数量级估计（2012年后目标误差在2-3倍内）。作者明确指出过去趋势不足以预测未来持续时间，且部分突破仍用较少算力实现；更新分析以官方报告形式补充，结论属当时观察。

[原文](https://openai.com/index/ai-and-compute)
