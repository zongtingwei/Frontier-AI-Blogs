---
article_id: 303c7f3dc85f3c3be420
source_content_hash: 571920f79299831b6bcfe2d4c32ed66ac703bb87b6277735462aa3151a3cce1a
generated_at: '2026-12-13T12:39:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 571920f79299831b6bcf
source_anchor: cluster the activations at each layer and fit a separate Jacobian to
  each cluster
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:39:38+00:00'
  source_content_hash: 571920f79299831b6bcfe2d4c32ed66ac703bb87b6277735462aa3151a3cce1a
  reading_scope: full_text
---

# J++ lens：改进的 Jacobian 可解释性读出方法

Anthropic 可解释性团队的月度更新介绍 J++ lens，是对 J-lens 的改进。方法上按层对激活聚类、为每簇拟合独立 Jacobian，并用学习到的权重组合以丢弃产生噪声读出的簇，同时纳入 R-lens 的层级相关性传播反向传播和事后过滤伪读出 token，输出仍是每层单个线性映射，可直接替换 J-lens。博客称在其评测中，J++ lens 比 J-lens 或 R-lens 更可靠地呈现模型推理使用的中间潜变量，并发布了代码、lenses 和 Neuronpedia 交互演示。

**阅读价值：**可解释性研究者可参考其聚类 Jacobian 与权重组合的改进思路，并直接试用已发布的代码、模型 lenses 和在线演示，作为 J-lens 的替换方案复现或对比实验。

**证据与限制：**该更新明确说明内容属初步实验，非成熟论文；改进效果仅基于团队自报的评测，未给独立验证；发布时附带的具体代码与演示仅代表当时状态。

[原文](https://transformer-circuits.pub/2026/october-update/index.html)
