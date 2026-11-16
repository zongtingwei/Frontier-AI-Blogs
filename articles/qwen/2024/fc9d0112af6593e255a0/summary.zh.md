---
article_id: fc9d0112af6593e255a0
source_content_hash: 9bf0828c78303dd5f2bd6e9c29c482af7c3cf6bbd9c0b1adc653e0ed8f1cb33d
generated_at: '2026-11-16T13:02:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9bf0828c78303dd5f2bd
source_anchor: Qwen1.5-MoE-A2.7B contains only 2.0 billion non-embedding parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:50+00:00'
  source_content_hash: 9bf0828c78303dd5f2bd6e9c29c482af7c3cf6bbd9c0b1adc653e0ed8f1cb33d
  reading_scope: full_text
---

# Qwen1.5-MoE：以三分之一激活参数达到7B模型性能

Qwen1.5-MoE-A2.7B采用细粒度专家、upcycling初始化以及共享专家与路由专家机制，总参数14.3B、激活参数2.7B。博客报告其在MMLU、GSM8K、HumanEval和多语言评测中接近7B模型，训练成本较Qwen1.5-7B降低75%，单张A100-80G上的推理速度约快1.74倍。

**阅读价值：**可用于研究稀疏MoE架构、专家路由和从现有密集模型转换的训练策略，也提供了Transformers源代码安装及vLLM部署示例。

**证据与限制：**性能、成本和速度来自博客所述基准与单张A100-80G测试；聊天模型仍有改进空间，结果不能外推到所有硬件、任务或部署环境。

[原文](https://qwenlm.github.io/blog/qwen-moe)
