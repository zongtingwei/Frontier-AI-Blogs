---
article_id: 3b62da45e2dc94f7a646
source_content_hash: 9a0a20dad0169a191f139f4e19643ee90c384ac92a39beac451cbefcf5f6e9a1
generated_at: '2026-12-16T12:54:10+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 9a0a20dad0169a191f13
source_anchor: Trained with 12T tokens, Seed-OSS-36B has achieved impressive results
  on mainstream benchmarks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:10+00:00'
  source_content_hash: 9a0a20dad0169a191f139f4e19643ee90c384ac92a39beac451cbefcf5f6e9a1
  reading_scope: full_text
---

# Seed-OSS-36B开源：长上下文与可调思考预算

Seed-OSS-36B 按 Apache-2.0 许可开源，使用12T tokens训练，原生支持最长512K上下文，面向推理、智能体和通用任务，并允许调节推理长度。Base 版采用加入合成指令数据的预训练，同时发布不含此类数据的 Base-woSyn；官方称合成数据改善多数基准，Instruct 版在同规模开源模型的数学、代码、推理、智能体和长文本评测中接近或达到最佳水平。

**阅读价值：**成对提供有无合成指令数据的基座，便于研究预训练数据对后训练的影响；可调思考预算和长上下文设计可用于控制实际推理成本，以及开展工具使用、问题解决和长文档实验。

**证据与限制：**能力结论来自发布时官方评测，正文以图片呈现分数，未在文本中列出基准数值、对比模型和测试成本。“低成本实用”与同规模最佳等表述不能外推到所有硬件、任务或后续模型。

[原文](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release)
