---
article_id: 0264f4af9f563f242d43
source_content_hash: c298cae90e56f01f80dbbc96227c919fc61df913890f6f917af5768141b74879
generated_at: '2026-11-13T08:17:56+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: a0b58c1884444e
source_anchor: Linear feature classifiers can be competitive, and sometimes even outperform,
  those based on raw-activations.
validation: schema, Chinese text, exact source anchor, source version
---

# 将字典学习特征用于分类器的初步研究

文章以生物武器相关提示的有害性分类为例，比较字典学习特征与原始激活上的分类器，发现特征在部分合成及跨语言、编码数据上表现相当或更好，但人工专家数据未显示一致优势。特征可解释性帮助发现学术写作格式与无害标签的伪相关，并揭示两类分类器均可受其干扰；训练标签格式、领域数据比例和上下文池化方式都会影响结果。

**阅读价值：**为可解释分类器和数据集审计提供研究参考：用特征定位伪相关，同时保留原始激活作为强基线，并分别评估分布外与专家构造数据。

**证据与限制：**作者明确将其定位为初步实验；主要依赖合成数据，人工数据集较小，收益随模型和聚合方法变化。可解释性不保证鲁棒性，也未证明实际生物风险防护效果。

[原文](https://transformer-circuits.pub/2024/features-as-classifiers/index.html)
