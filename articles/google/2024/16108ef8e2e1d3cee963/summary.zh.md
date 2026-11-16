---
article_id: 16108ef8e2e1d3cee963
source_content_hash: d48bad2fdf6ab2e8f3d3a6aee7cd44a513b3092a2a858a095413ab30e830bd5e
generated_at: '2026-11-16T15:48:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d48bad2fdf6ab2e8f3d3
source_anchor: Open-Endedness is Essential for Artificial Superhuman Intelligence
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:31+00:00'
  source_content_hash: d48bad2fdf6ab2e8f3d3a6aee7cd44a513b3092a2a858a095413ab30e830bd5e
  reading_scope: full_text
---

# 立场论文：开放性对超人类人工智能至关重要（Open-Endedness is Essential for Artificial Superhuman Intelligence）

报告是 Google DeepMind 团队的立场论文（ICML 2024）。核心主张：仅靠在静态互联网数据上扩大基础模型训练无法达到 ASI，开放性（open-endedness）是任何 ASI 的必要属性。作者给出形式化定义：以外部观察者的统计模型为参照，当系统产出的产物序列既具有新颖性（总有更不可预测的未来产物）又具有可学习性（更长历史使产物更可预测）时即为开放系统。报告以该定义分析 AlphaGo（对人类开放但领域狭窄）、AdA（约1个月后新颖性趋于平台期）、POET（受环境参数化限制）以及当代基础模型（固定数据分布使其不开放）。第3节提出四条通往开放性基础模型的路径：强化学习探索、自我改进、任务生成、进化算法（如 FunSearch、Eureka）；第4节讨论五类安全风险，包括 AI 创造与代理、人类理解与引导、社会适应及涌现风险。

**阅读价值：**可用于理解开放性概念的形式化框架，以及将进化算法、自动课程、自改进循环与基础模型结合的具体研究方向；安全部分为设计开放系统时的人类监督、可控性和社会影响提供了问题清单。

**证据与限制：**这是立场论文而非实验研究：ASI 相关论断属于观点与推测，开放性定义依赖观察者选择且需要预先固定损失函数；引用的 AdA 新颖性平台期、FunSearch 数学发现等结果均为各自原论文的特定条件下的结果。

[原文](https://arxiv.org/pdf/2406.04268v1)
