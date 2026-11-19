---
article_id: 19db43d163782f109961
source_content_hash: 1a826704b53c5a24476987a1c33de8e20336779137dcc04a0326a1edafa246b2
source_summary_hash: da0dce0ec912a85857d4e41a6c3aa899f0c26baf583221a2c9c0b5ed38f468ff
generated_at: '2026-11-19T07:34:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Hy4 flash has 224 billion total parameters (including 64 billion Engram
  parameters) with only 12 billion active parameters
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T07:35:41+00:00'
  input_hash: dbfb381acd079cc42b3a323cdbdfe0fa6be31e837b9270bdc3cc92fdcbe6ab76
---

# Tencent Launches Hy4 flash to Power High-Speed, Cost-Efficient AI Deployment for Everyday Workflows

Tencent released Hy4 flash, a model with 224 billion total parameters (including 64 billion Engram parameters) but only 12 billion active parameters, supporting multimodal input and up to 1 million token context. Pricing is about $0.070 per million input tokens, $0.281 per million output tokens, and $0.003 for cached input. Using hybrid attention, LatentMoE, and Engram architectures, with a KV cache 1/24 of Hy3's and 1/6 of Hy4's, plus megakernel, 4-bit quantization, and DFly, it decodes at over 150 tokens per second. On Tencent's internal WorkIndex benchmark (slide creation, document editing, table repair, audio/video processing, etc.), per-task cost is roughly 1/13 of Hy4 Preview, 1/20 of Hy4, and 1/8 of DeepSeek-V4.1-Flash-1017; in blind evaluations by 85 internal users across 259 tasks, satisfaction was close to Claude Haiku 5.5 with the shortest task completion time. It was available on Tencent Cloud TokenHub, WorkBuddy, Yuanbao, and WeCom, with open-sourcing planned.

## Practical use

Useful for assessing cost-speed tradeoffs on everyday office tasks like document processing, slide generation, and deep research; its architectural and engineering choices (hybrid attention, LatentMoE, Engram, 4-bit quantization, megakernel inference) serve as a reference for low-cost large-scale deployment.

## Evidence and limitations

Performance and cost figures come from Tencent's self-reported internal WorkIndex benchmark and internal employee blind tests, not independent third-party validation; the DeepSeek-V4.1-Flash-1017 comparison used Max-tier peak pricing. The claimed satisfaction and speed advantages cover only 259 tasks in 27 categories, and free and 50%-discount pricing ends November 30, 2026, so pricing may change.

[Source](https://www.tencent.com/tencent-launches-hy4-flash-to-power-high-speed-cost-efficient-ai-deployment-for-everyday-workflows)
