---
article_id: 2421dd4f951d00436620
source_content_hash: 7b73c9315546ff0aa5dd7757467dee1c0ee19998c452ff7e3b99d60db1cc0315
generated_at: '2026-11-16T11:12:16+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 7b73c9315546ff0aa5dd
source_anchor: Agents are systems that would adapt their policy if their actions influenced
  the world
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:15+00:00'
  source_content_hash: 7b73c9315546ff0aa5dd7757467dee1c0ee19998c452ff7e3b99d60db1cc0315
  reading_scope: full_text
---

# 以因果发现识别系统中的智能体

《Discovering Agents》提出首个形式化因果定义：若行动影响世界的方式发生变化，智能体会相应调整策略。论文以老鼠在冰面寻找奶酪为例，给出从干预数据发现机制化因果图、转为博弈图及因果影响图，再在附加假设下反向转换的算法，用于判断系统是否含智能体并分析激励。

**阅读价值：**这些工具可在训练前检查因果影响图是否匹配训练设置，为智能体激励与安全属性分析增加实验依据，并纠正错误的因果建模。

**证据与限制：**方法依赖干预实验和因果发现，算法3还需额外假设；博客展示的是示例系统的安全分析改进，并非对所有现实或 AGI 系统的普遍验证。

[原文](https://deepmind.google/blog/discovering-when-an-agent-is-present-in-a-system)
