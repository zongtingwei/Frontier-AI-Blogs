---
article_id: 72c4be3a0e5521caebf8
source_content_hash: 6d1712505f71131fe7010763b7da323893a4664a71e954054c87c1165add3e1a
generated_at: '2026-11-16T11:12:21+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 6d1712505f71131fe701
source_anchor: Starting from a blank grid, AlphaChip places one circuit component
  at a time until it’s done
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:21+00:00'
  source_content_hash: 6d1712505f71131fe7010763b7da323893a4664a71e954054c87c1165add3e1a
  reading_scope: full_text
---

# AlphaChip以强化学习加速芯片布局

AlphaChip把芯片布局视为游戏，逐个放置元件并按最终布局质量获得奖励，利用边式图神经网络学习元件关系并跨芯片泛化；官方称其数小时可生成超越人类或相当的布局，而非数周或数月。该方法用于2020年以来三代Google TPU，也用于Axion处理器，MediaTek当时扩展该方法以改善先进芯片的功耗、性能和面积；博客同时发布Nature增刊、预训练检查点及AlphaChip名称。

**阅读价值：**可了解预训练、图表示与在线搜索在芯片布局中的组合，以及从开源方法到TPU和外部芯片设计的应用链条。

**证据与限制：**性能和应用影响主要来自Google及合作方报告，未在博客中给出统一第三方对照数据；MediaTek等引述属于合作方评价，覆盖逻辑综合、制造等更多阶段仍是未来设想。

[原文](https://deepmind.google/blog/how-alphachip-transformed-computer-chip-design)
