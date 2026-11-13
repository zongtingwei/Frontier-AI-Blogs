---
article_id: b0b05dd056f72fe0034c
source_content_hash: c42b4e446550d72d39509d75a9c4996558be94bf7018629a94904872619c1ba0
generated_at: '2026-11-13T08:01:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: a74ca3fcc6dcdf
source_anchor: the sensitivity of one feature is not representative of how well the
  SAE captures
validation: schema, Chinese text, exact source anchor, source version
---

# 神经网络回路研究进展：2024年7月

这份研究更新梳理机制可解释性的五类障碍：遗漏特征、跨层叠加、注意力叠加、干扰权重，以及从局部回路走向整体理解；同时将线性表示界定为可加组合与强度缩放，讨论其对多维特征的约束。文章还报告小型 Transformer 回路表格的复现经验，并用 Claude 筛选概念相关文本评估特征敏感度，发现单个命名特征经常遗漏相关片段，提示概念可能由多个特征共同表示。

**阅读价值：**为研究者选择可解释性课题、检查回路复现细节，以及区分特征的概念相关性与覆盖能力提供参考。

**证据与限制：**作者明确将内容定位为初步想法与实验；稀有特征“暗物质”及若干叠加机制仍属假说。回路复现比例限于小模型，概念筛选依赖模型评分与人工抽查，尚不能完整解释概念表示。

[原文](https://transformer-circuits.pub/2024/july-update/index.html)
