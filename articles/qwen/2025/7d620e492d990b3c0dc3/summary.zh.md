---
article_id: 7d620e492d990b3c0dc3
source_content_hash: 597e7e2757a701199fdcb99ce647364ecab3a815159c5a80fcb4b5a800c48cd3
generated_at: '2026-11-16T12:46:58+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 597e7e2757a701199fdc
source_anchor: it seamlessly processes diverse inputs including text, images, audio,
  and video
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:57+00:00'
  source_content_hash: 597e7e2757a701199fdcb99ce647364ecab3a815159c5a80fcb4b5a800c48cd3
  reading_scope: full_text
---

# Qwen2.5-Omni：端到端多模态模型发布

博客介绍 Qwen2.5-Omni-7B，采用 Thinker-Talker 架构端到端处理文本、图像、音频和视频输入，并以流式方式生成文本与自然语音。博客提出 TMRoPE 时间对齐多模态位置编码，用于同步视频与音频时间戳。官方评测称其在 OmniBench 等多模态任务上达到当时先进水平，音频能力超过同规模的 Qwen2-Audio，与 Qwen2.5-VL-7B 表现相当。

**阅读价值：**可用于了解该端到端多模态模型的架构设计（Thinker-Talker、TMRoPE）与评测结果；模型权重当时在 Hugging Face、ModelScope 等平台开放下载，并附技术文档和 Demo。

**证据与限制：**评测结果为官方自报的基准对比，未提供第三方验证；文章未给出具体分数数字，需查阅论文核实；后续改进计划仅为官方预期。

[原文](https://qwenlm.github.io/blog/qwen2.5-omni)
