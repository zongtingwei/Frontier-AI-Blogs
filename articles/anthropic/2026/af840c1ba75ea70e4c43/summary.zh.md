---
article_id: af840c1ba75ea70e4c43
source_content_hash: 8e746c98cd68c5ce19e03cd11c8b4deca5904b9beb8b54cbd36a36bfad61bd8e
generated_at: '2026-12-31T05:26:11+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8e746c98cd68c5ce19e0
source_anchor: a neuron will contribute two unrelated concepts at once in about 1%
  or fewer of the cases
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:26:11+00:00'
  source_content_hash: 8e746c98cd68c5ce19e03cd11c8b4deca5904b9beb8b54cbd36a36bfad61bd8e
  reading_scope: full_text
---

# 回归神经元基础的可解释性（上）：回应三个反对理由

博客介绍通过解读每个 MLP 神经元的输出向量（用 J-lens 读取其促升的 token），并用消融、跨层注入输出向量等干预手段验证假设，回应了三条反对以神经元为单位研究语言模型的理由。结果发现：一次激活同时加入两个无关概念（type 3）的情况约占 1% 或更少，在四个模型（8B 至 32B 参数）中筛出 35 个此类神经元；神经元输出向量在大部分层间保持含义基本不变，概念随深度变化多因后续神经元加入新侧面；在 Llama-3.1-8B-Instruct 中追踪 18 个事实，删除一个事实通常需移除 44 至 273 个神经元，但只需删除与该事实相关或相关的可解释神经元即可改变答案。

**阅读价值：**提供一套用 J-lens 读出、J-share 分类和干预测试来解释单个神经元功能的方法，可用于判断事实存储位置、设计模型编辑与遗忘方案，例如博客指出针对主体 token 中层的编辑方法会漏掉书籍—作者类事实。

**证据与限制：**结果仅覆盖 8 至 32B 参数的四个模型，未做规模扩展研究；J-lens 读出只是可解释性的代理指标且存在已知弱点；干预测试只证明哪些神经元是必要条件而非充分条件；研究属于机制分析参考价值，不能直接推广到所有模型或任务。

[原文](https://alignment.anthropic.com/2026/neuron-basis-theory)
