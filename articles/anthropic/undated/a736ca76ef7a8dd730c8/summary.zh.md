---
article_id: a736ca76ef7a8dd730c8
source_content_hash: dbe9052ecdb3938a0f52c2f124eb0379551188a432b954aea3e35fe3686c6358
generated_at: '2026-11-13T08:02:32+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 836b697025bc4b
source_anchor: the similarity in active features (as measured by intersection-over-union,
  IoU) increases with increasing sample length.
validation: schema, Chinese text, exact source anchor, source version
---

# 模型回路研究更新：2025年9月

文章重新检查跨语言文本的特征表示，发现活跃特征的交并比（IoU）随样本长度增加而上升。研究比较英法对应段落的首句与末句，发现末句的跨语言特征重合度更高；对不相关段落进行同样比较时，结果方向相反。这些初步实验支持模型在更长上下文中形成更丰富表示的解释，而非仅由杂散激活或与语义无关的特征造成重合度上升。

**阅读价值：**为跨语言表示研究提供可复用的对照设计：同时比较对应与不相关文本的首末句，帮助判断上下文长度对特征相似度指标的影响。

**证据与限制：**作者明确将其定位为初步实验。结果支持一种解释，但未充分排除其他机制；所述首末句实验主要涉及英法文本，不能直接推广至所有语言和模型。

[原文](https://transformer-circuits.pub/2025/september-update/index.html)
