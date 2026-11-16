---
article_id: 67b2d3546c4ba3218d51
source_content_hash: 9360f6c35e2518475e082abdcee25375484f3b922d50f2c8ed339ef3f8036923
generated_at: '2026-11-16T11:12:29+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 9360f6c35e2518475e08
source_anchor: The system we describe, ∂ILP, is robust to noise, data-efficient, and
  produces interpretable rules.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:28+00:00'
  source_content_hash: 9360f6c35e2518475e082abdcee25375484f3b922d50f2c8ed339ef3f8036923
  reading_scope: full_text
---

# ∂ILP：从噪声数据学习可解释规则

博客介绍结合深度学习感知与符号程序合成的∂ILP，它用梯度下降搜索程序，并依据输出与参考数据的冲突修订规则。在数字图像大小比较任务中，标准神经网络只能泛化到新图像，不能泛化到未见数字组合；∂ILP则可学习小于关系的传递性，仅见过40%的数字组合时仍取得较低测试误差。

**阅读价值：**可用于理解如何同时获得视觉泛化、符号泛化、数据效率和可读、可验证的规则，也为将类似系统接入强化学习智能体或更大深度模块提供研究参考。

**证据与限制：**证据来自博客所述特定归纳实验及当时发表于JAIR的论文；40%结果不等于其他任务上的普遍优势，强化学习集成仍属未来计划。

[原文](https://deepmind.google/blog/learning-explanatory-rules-from-noisy-data)
