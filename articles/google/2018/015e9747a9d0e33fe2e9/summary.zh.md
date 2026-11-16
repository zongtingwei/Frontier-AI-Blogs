---
article_id: 015e9747a9d0e33fe2e9
source_content_hash: a848aa88227d86264ff10f75ac8f3ba90b181c141fa1284694ec9fdd5e4d5cd4
generated_at: '2026-11-16T11:12:33+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: a848aa88227d86264ff1
source_anchor: we found that these interpretable neurons are no more important than
  confusing neurons with difficult-to-interpret activity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:33+00:00'
  source_content_hash: a848aa88227d86264ff10f75ac8f3ba90b181c141fa1284694ec9fdd5e4d5cd4
  reading_scope: full_text
---

# 通过删除神经元理解深度学习

研究借鉴神经科学的损伤实验，在图像分类网络中删除单个或成组神经元，并测量性能变化。结果显示，容易解释的“猫神经元”等高选择性神经元并不比活动模式难解释的神经元更重要；能正确分类未见图像、泛化较好的网络，也比仅记忆训练图像的网络更能承受删除。作者提出用这种鲁棒性测量辅助识别不良记忆，并研究全部神经元而非只研究易解释者。

**阅读价值：**该方法可用于网络可解释性分析和泛化诊断，提供比观察单个选择性神经元更直接的性能干预实验。

**证据与限制：**结论来自文中的图像分类实验，抗删除并不保证网络不会失效或必然泛化；作者也指出泛化网络仍可被破坏，不能将结果无条件推广到所有架构和任务。

[原文](https://deepmind.google/blog/understanding-deep-learning-through-neuron-deletion)
