---
article_id: b90ce025dc5cb9815d0d
source_content_hash: da9f0ce01e899d0996b908fa17e68ef3a76c17a724b69334aee9c747de3a041b
generated_at: '2026-11-16T07:18:07+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: da9f0ce01e899d0996b9
source_anchor: QSA compresses the sequence into micro-blocks within each layer, reducing
  both the attention cost
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:18:06+00:00'
  source_content_hash: da9f0ce01e899d0996b908fa17e68ef3a76c17a724b69334aee9c747de3a041b
  reading_scope: full_text
---

# Qwen3.8-Flash-Next：降低训练与长上下文推理成本的混合架构

博客介绍开放权重的多模态MoE模型Qwen3.8-Flash-Next，作为Qwen4架构预览，结合GDN与微块稀疏注意力QSA、四分支门控残差、N-gram嵌入及Muon优化器。模型主干125B参数，另有51B嵌入参数，每词元激活6B参数。官方报告其训练成本约为Qwen3.7-Plus的九分之一，编码和办公评测表现更好；原生上下文为262,144词元，可通过YaRN扩展至百万词元。

**阅读价值：**可用于研究长上下文注意力与索引开销的压缩、嵌入表卸载及优化器参数分工；文中评测和当时的API接入示例可为编码助手、办公代理的选型与复现提供参考。

**证据与限制：**性能和成本均为官方报告，部分评测使用内部基准、修正后的题目或不同测试框架，不能直接等同于实际业务收益。百万词元下8.6倍预填充吞吐量依赖90%前缀缓存命中率；注意力内核加速也不等于端到端加速。51B嵌入参数不计入逐词元矩阵乘法预算，但仍需存储。

[原文](https://qwen.ai/blog?id=qwen3.8-flash-next)
