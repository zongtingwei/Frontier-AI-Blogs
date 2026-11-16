---
article_id: 76fc92e539f26f5b10df
source_content_hash: 5bffc5bdccd4faaf456b613a010f9c3a52d164dcced2f9d298dbda8391ae8be2
generated_at: '2026-11-16T08:43:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5bffc5bdccd4faaf456b
source_anchor: achieve a code inference speed of 2,146 tokens/s
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:54+00:00'
  source_content_hash: 5bffc5bdccd4faaf456b613a010f9c3a52d164dcced2f9d298dbda8391ae8be2
  reading_scope: full_text
---

# Seed Diffusion Preview：推理速度达2,146 tokens/s的扩散语言模型

字节跳动Seed于2025年7月31日发布实验性扩散语言模型Seed Diffusion Preview，以结构化代码生成作为实验领域验证离散扩散路线。技术方案包括两阶段扩散训练（掩码填充加基于编辑距离的编辑训练）、约束顺序训练以及基于on-policy学习的并行解码，并采用块级并行采样与KV缓存等工程优化。官方报告代码推理速度达2,146 tokens/s，较同规模自回归模型快5.4倍，代码生成基准表现相当，并在CanItEdit等需要全局规划的代码编辑任务上以54.3对50.5的pass@1超过自回归模型。

**阅读价值：**了解离散扩散语言模型在推理加速上的具体训练策略与工程实现路径；论文和模型主页可查技术细节，对研究非自回归解码、代码编辑模型或块级推理优化有直接参考价值。

**证据与限制：**为Preview实验版本，验证域限于结构化代码生成任务，官方报告的速度与质量数据基于其自选基准，未涉及自然语言任务或大规模部署效果；团队表示将持续探索其扩展规律。

[原文](https://seed.bytedance.com/en/blog/seed-research-seed-diffusion-preview-released-a-diffusion-language-model-delivering-breakthrough-2-146-tokens-s-inference-speed)
