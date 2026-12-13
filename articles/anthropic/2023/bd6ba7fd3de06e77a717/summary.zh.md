---
article_id: bd6ba7fd3de06e77a717
source_content_hash: c75498c0fc9632a32a2c829b32cdbd78c735420e9b646985a39454539e3bac6f
generated_at: '2026-12-13T12:38:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c75498c0fc9632a32a2c
source_anchor: letting us scale up influence functions to large language models with
  up to 52 billion parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:38:22+00:00'
  source_content_hash: c75498c0fc9632a32a2c829b32cdbd78c735420e9b646985a39454539e3bac6f
  reading_scope: full_text
---

# 用影响函数追踪大语言模型输出与训练数据的关系

博客介绍了 Anthropic 论文《Studying Large Language Model Generalization with Influence Functions》，该工作将统计学的 influence functions 技术扩展到最大 52 billion 参数的语言模型，用于识别对给定模型输出影响最大的训练序列。研究发现泛化模式随模型规模变得更抽象：8.1 亿参数模型的影响序列多为共享 token 的表面相似文本，52 billion 参数模型则呈现主题层面（如 AI 生存本能、跨语言影响）的关联；影响整体呈幂律分布但仍较分散，表明输出并非逐 token 背诵训练样例；影响在层间大致均匀，但具体查询常定位于底层（措辞）与中层（抽象主题）。

**阅读价值：**可用于理解模型输出的训练数据来源、判断泛化是记忆还是抽象表征，并为将 top-down 影响分析与机制可解释性（定位神经元和电路）结合提供方法参考。

**证据与限制：**该论文针对预训练模型，博客指出扩展到微调场景（如监督学习和 RLHF）尚待研究；影响函数是反事实近似而非精确度量；结论基于 8.1 亿至 52 billion 参数的特定模型与少量查询示例，跨语言实验仅覆盖韩语和土耳其语翻译案例。

[原文](https://www.anthropic.com/research/influence-functions)
