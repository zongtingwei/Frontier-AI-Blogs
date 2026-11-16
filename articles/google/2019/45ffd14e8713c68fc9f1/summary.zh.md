---
article_id: 45ffd14e8713c68fc9f1
source_content_hash: 9133545056251756bd27b15e37b9042e682f561d5742bcf844813ddec7da5b18
generated_at: '2026-11-16T15:44:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9133545056251756bd27
source_anchor: a metric, counterfactual token fairness (CTF), for measuring
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:56+00:00'
  source_content_hash: 9133545056251756bd27b15e37b9042e682f561d5742bcf844813ddec7da5b18
  reading_scope: full_text
---

# Counterfactual Fairness in Text Classification through Robustness 技术报告：反事实词公平性指标与CLP训练方法

该报告研究文本分类中的反事实公平性，提出通过替换身份词（如将gay替换为straight）生成反事实样本，并定义可计算的指标counterfactual token fairness（CTF）来衡量模型对身份词替换的敏感性。作者比较三种方法：blindness（将身份词统一替换为IDENTITY）、counterfactual augmentation（用反事实样本增广训练集）和counterfactual logit pairing（CLP，在损失中加入反事实对的logit差惩罚项）。实验基于160K条Wikipedia评论的Kaggle毒性分类数据集，以50个身份词（35个训练词、12个保留词）评测。结果显示：blindness将CTF gap降为0但无法处理非对称反事实且泛化差；CLP（λ≥1）在非毒性评论上CTF gap降至约0.007以内，对保留词也有一定泛化（λ=5时gap 0.076，低于基线0.091）；所有方法AUC稳定在0.962–0.964，未损害整体准确率，但不同方法在TPR gap与TNR gap之间呈现不同权衡。报告还讨论了非对称反事实（如攻击脆弱群体的评论不应要求预测相同）问题及识别启发式。

**阅读价值：**可用于理解和实践文本分类器（尤其是毒性/内容审核模型）的公平性评测与去偏：CTF指标可直接用于量化身份词替换导致的预测差异，CLP训练方案可作为引入公平正则项的参考实现，权衡表（CTF gap、TPR/TNR gap、AUC）有助于按业务优先级选择方法。

**证据与限制：**结果基于Wikipedia评论毒性分类及合成模板句子，方法仅覆盖单token身份词替换（含少量bigram评测），不涉及更一般的反事实公平；CLP会等化非对称反事实的预测，导致识别毒性评论的TPR下降；保留词上的gap仍明显大于训练词；非对称反事实的识别仅有启发式，排除毒性评论不能覆盖所有情形。

[原文](https://arxiv.org/pdf/1809.10610)
