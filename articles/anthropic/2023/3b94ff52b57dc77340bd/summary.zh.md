---
article_id: 3b94ff52b57dc77340bd
source_content_hash: d51a4f993a29e8c1e7829e99ee2e2bb366206203a4da2e10efdb3726556463c0
generated_at: '2026-11-13T07:43:33+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 602f2f90591708
source_anchor: When we prompt the model to consider a particular country's perspective
validation: schema, Chinese text, exact source anchor, source version
---

# 衡量语言模型对全球主观意见的代表性

研究基于跨国调查构建 GlobalOpinionQA，并定义按国家比较模型回答与人类回答相似度的指标。对一个经 Constitutional AI 训练的模型进行实验后，作者发现默认回答更接近美国及部分欧洲、南美国家的意见；指定国家视角可改变回答，但也可能引入有害文化刻板印象。将问题翻译成目标语言，并不必然使回答最接近该语言使用者的意见。

**阅读价值：**为检查模型默认价值倾向、国家视角提示及多语言输出提供可复用的数据集与评估思路。

**证据与限制：**摘要仅报告一个模型的实验；与调查回答相似不等于完整代表某国人群，也不能直接衡量观点的正确性或公平性。

[原文](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models)
