---
article_id: d9dae34659e8c5389de7
source_content_hash: fe4db2ef71a4dbc7967bf9e9f2bf42fb7829eed20e54b2e20252652b0a0ec372
generated_at: '2026-11-16T11:22:38+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: fe4db2ef71a4dbc7967b
source_anchor: You can fine-tune Gemma models on your own data to adapt to specific
  application needs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:37+00:00'
  source_content_hash: fe4db2ef71a4dbc7967bf9e9f2bf42fb7829eed20e54b2e20252652b0a0ec372
  reading_scope: full_text
---

# Gemma 开放模型发布：2B、7B 权重与微调、安全工具

博客发布 Gemma 2B 和 7B 开放模型权重，两种规模均有预训练版与指令微调版，并介绍 JAX、PyTorch、TensorFlow 工具链及本地、云端部署支持。官方报告其在关键基准上超过部分更大模型，并介绍训练数据过滤、指令版微调与人类反馈强化学习，以及红队和对抗评估。配套工具包提供安全分类、行为调试与开发指导；当时使用条款允许负责任的商业使用和分发。

**阅读价值：**可作为选择轻量模型、开展摘要或检索增强生成适配的起点，并据此查找推理、监督微调、安全分类和调试工具入口。

**证据与限制：**性能结论来自官方报告，所供正文未列具体基准分数或测试配置，细节需查技术报告与模型卡；安全措施不保证消除风险，开放权重也不意味着商业使用不受条款约束。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-open-models)
