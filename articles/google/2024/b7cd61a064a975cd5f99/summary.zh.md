---
article_id: b7cd61a064a975cd5f99
source_content_hash: bf6f3a3acb11024c5f0671270668b7c3a5362e2cd8ff6e0e1550a1a846f16ec0
generated_at: '2026-11-16T11:21:57+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: bf6f3a3acb11024c5f06
source_anchor: Trillium has 4.7x peak compute performance per chip compared to the
  prior generation, TPU v5e.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:57+00:00'
  source_content_hash: bf6f3a3acb11024c5f0671270668b7c3a5362e2cd8ff6e0e1550a1a846f16ec0
  reading_scope: full_text
---

# CPU、GPU 与 TPU 有何区别：以 Trillium 为例

博客从处理器的用途解释区别：CPU 处理通用任务，GPU 用于图形渲染和 AI 等加速计算，Google 的 TPU 则专为 AI 计算设计。文章介绍当时向 Google Cloud 客户开放预览的第六代 TPU Trillium，官方报告其单芯片峰值算力为 TPU v5e 的 4.7 倍，能效比上一代提高 67%，并列举 RNA 分析与文本生成视频的早期客户用途。

**阅读价值：**适合建立三类处理器的基础概念，并理解峰值算力、能效和专用硬件设计分别衡量什么，为阅读 AI 基础设施资料提供背景。

**证据与限制：**性能与能效数字来自官方介绍，文中未给出测试条件或具体任务基准；峰值算力倍数不能直接视为所有应用的实际加速倍数。RNA 分析仅为用途举例，没有疾病检测效果或临床验证结果。

[原文](https://blog.google/innovation-and-ai/products/difference-cpu-gpu-tpu-trillium)
