---
article_id: bd6ba7fd3de06e77a717
source_content_hash: 483954d3d7eb3c97ec4989752715afe03e484c5610d12b7d3095a20316116339
generated_at: '2026-11-13T07:43:18+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d545084ce42c7a
source_anchor: Perhaps the most striking trend is that the patterns of generalization
  become more abstract with model scale.
validation: schema, Chinese text, exact source anchor, source version
---

# 将模型输出追溯到训练数据

文章介绍用影响函数从模型输出反向寻找重要训练样本，并将方法扩展至 520 亿参数模型。对不同规模预训练模型的比较显示，较大模型的影响样本更偏向抽象主题关联，跨语言影响也更强；影响通常呈幂律分布，但并非只由少数样本决定。研究还分析影响在网络层间的分布，发现具体查询中底层和顶层更关注措辞，中间层更倾向抽象主题。

**阅读价值：**为区分表面文本重合与概念层面的泛化提供分析思路，也为连接训练数据归因和网络内部机制研究提供参考。

**证据与限制：**研究聚焦预训练模型，扩展到微调仍是后续方向；影响分数属于近似估计，所观察的分布不能证明所有输出都不存在记忆，也不能据角色扮演文本推断模型具有真实意图。

[原文](https://www.anthropic.com/research/influence-functions)
