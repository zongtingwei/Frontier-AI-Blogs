---
article_id: bd71c4b90a72f4029f27
source_content_hash: 9b7a8fb72f7ffe65d13fa76e8719699778eecfacce6fd795045a0eebb0f153d0
generated_at: '2026-11-16T11:11:54+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 9b7a8fb72f7ffe65d13f
source_anchor: we’ve demonstrated an average 4% bitrate reduction across a large,
  diverse set of videos
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:53+00:00'
  source_content_hash: 9b7a8fb72f7ffe65d13fa76e8719699778eecfacce6fd795045a0eebb0f153d0
  reading_scope: full_text
---

# MuZero用于YouTube视频压缩码率控制

DeepMind与YouTube把MuZero用于开源VP9编码器libvpx，由MuZero-RC替代默认码率控制机制，逐帧选择量化参数QP，在相近质量下降低码率。自我竞争机制将当前表现与历史表现比较，把复杂压缩目标转成WIN/LOSS信号，以适应视频内容和质量的变化；官方报告称，在部分YouTube直播流量上线后，大批多样视频平均码率降低4%。

**阅读价值：**为强化学习处理编码器中的序列决策提供了实际案例，包括跨视频泛化、质量与码率约束，以及把多项目标转成可优化信号的方法。

**证据与限制：**结果来自官方介绍的预印本和部分线上流量，4%是特定视频集合上的平均值；当前只替代QP选择这一编码环节，并未证明能自动完成全部编码决策或推广到其他现实系统。

[原文](https://deepmind.google/blog/muzeros-first-step-from-research-into-the-real-world)
