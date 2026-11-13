---
article_id: 426fcdeae8e2b7497e5a
source_content_hash: 27c989cd461e9f970f248b86ddba4c9ac0183c33519e598fb689c44871b16b42
generated_at: '2026-11-13T08:11:50+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0b0b4aab20c66b
source_anchor: We find that feature steering is remarkably effective at modifying
  model outputs in specific, interpretable ways.
validation: schema, Chinese text, exact source anchor, source version
---

# 扩展单义性：从 Claude 3 Sonnet 提取可解释特征

研究将稀疏自编码器扩展到 Claude 3 Sonnet 的中间层残差流，训练约百万、四百万和三千四百万特征的字典，并用缩放规律指导计算资源分配。结果发现跨语言、跨模态及代码语义等抽象特征，抽样自动评估显示其平均可解释性高于单个神经元。特征干预能够改变输出，归因与消融案例也揭示部分中间计算，但这些结果尚未证明特征可用于可靠保障模型安全。

**阅读价值：**为研究者提供大模型特征提取、语义检验、定向搜索及因果干预的方法参考，也展示了为何应结合归因和消融，而非仅凭激活强度判断特征的重要性。

**证据与限制：**研究主要覆盖单个模型的一个中间层，特征提取远不完整；训练损失只是可解释性的代理指标。干预常超出自然激活范围，安全相关特征的存在不代表模型具有恶意目标，也不证明其正常运行时会实施相应行为。

[原文](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html)
