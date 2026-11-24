---
article_id: af840c1ba75ea70e4c43
source_content_hash: f969c8089c1ba9ed4fc9261fa3c6e24220829410209dc072ec2cb38b80f15651
generated_at: '2026-11-24T06:04:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f969c8089c1ba9ed4fc9
source_anchor: a neuron will contribute two unrelated concepts at once in about 1%
  or fewer of the cases
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:04:06+00:00'
  source_content_hash: f969c8089c1ba9ed4fc9261fa3c6e24220829410209dc072ec2cb38b80f15651
  reading_scope: full_text
---

# 回归神经元基础的可解释性（一）：回应三个质疑

博客介绍通过解读每个 MLP 神经元写入残差流的输出向量（用 J-lens 读出）并结合干预实验，重新检验让可解释性研究放弃神经元基础的三个观察：神经元多义、表征跨层漂移、事实分布式存储。结果发现单个激活同时贡献两个无关概念的情况在抽样中约占 1% 或更少；神经元输出向量在大部分层中保持大致相同含义；在 Llama-3.1-8B-Instruct 中追踪 18 个事实表明，事实虽经多条路径、需移除 44 至 273 个神经元才能抹除，但涉及的神经元与该事实相关，仍然可读。

**阅读价值：**帮助理解为何基于神经元的解释和分析仍可行，为设计模型事实编辑、遗忘方法提供依据——例如博客指出针对主题中间层 token 的编辑会遗漏书籍作者类事实，因为答案是在后面层中加入的。

**证据与限制：**结果覆盖 8 至 32B 参数的四个模型，未做规模扩展研究；J-lens 可读性只是可解释性的代理指标且有已知缺陷；消融实验只证明哪些神经元是必要的，而非充分的。

[原文](https://alignment.anthropic.com/2026/neuron-basis-theory)
