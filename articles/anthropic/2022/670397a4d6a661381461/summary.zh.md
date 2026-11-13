---
article_id: 670397a4d6a661381461
source_content_hash: dda99e7ce26e2ff65a6179cdb922bfda2692eed1e2e01e3619a5d8d66f82f073
generated_at: '2026-11-13T07:45:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c65d6c471e201
source_anchor: they struggle with calibration of P(IK) on new tasks.
validation: schema, Chinese text, exact source anchor, source version
---

# 语言模型大体知道自己知道什么

研究区分两种自我评估：判断已生成答案正确的概率 P(True)，以及不依赖具体候选答案、预测自己能否答对问题的 P(IK)。在合适格式下，较大模型在选择题和判断题上校准较好，参考多个自身样本也能改善答案评估；P(IK) 可部分跨任务泛化，并会随相关资料或数学提示增加而上升，但新任务上的校准仍有困难。

**阅读价值：**为设计回答置信度、自检流程及研究更诚实的模型提供参考，并帮助区分答案级正确性与问题级可回答性。

**证据与限制：**表现依赖任务和输入格式，P(IK) 在新任务上的校准不足；结果不意味着模型始终能识别自身错误，也未证明已经实现可靠诚实。

[原文](https://www.anthropic.com/research/language-models-mostly-know-what-they-know)
