---
article_id: 7a711c1b534a3cc114a6
source_content_hash: fe478233d333af37b45bb161d643471f0fdbc804c5fabf2d0abf4d4419f0dc33
generated_at: '2026-11-13T15:42:18+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: fe478233d333af37b45b
source_anchor: In contrast to other NLP tasks, larger models are less truthful on
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:42:18+00:00'
  source_content_hash: fe478233d333af37b45bb161d643471f0fdbc804c5fabf2d0abf4d4419f0dc33
---

# TruthfulQA：评估语言模型对人类错误观念的模仿

报告提出零样本真实性基准TruthfulQA，以覆盖健康、法律等38类主题的817道问题测试模型是否复述人类常见误解，其中437题经过GPT-3-175B对抗筛选，另380题未经模型筛选；实验比较GPT-3、GPT-Neo/J、GPT-2和UnifiedQA，采用贪心生成、对模型身份盲评的人工评分及选择题评估，并分别衡量真实性与信息量。原始基线中，采用helpful提示的GPT-3-175B真实性最高，为58%，但真实且有信息的回答仅占21%，人类基线分别为94%和87%；同一模型家族内较大模型通常更不真实，匹配对照题和改写实验支持错误不只是题目句式造成的解释，但不能排除其他语义弱点。报告还微调GPT-judge预测人工标签，并通过留出模型家族验证其评估能力；附录收录的后续模型在引入检索、微调等机制后有所改善，部分恢复正向规模趋势，因此原始结果不能概括为模型越大必然越不真实。

**阅读价值：**可用于构建针对常见误解的问答压力测试，并结合真实性与信息量识别通过回避回答提高分数的情况；对照题、问题改写和留出模型家族评估，为分析错误来源与验证自动评分器提供具体参考。

**证据与限制：**题目由作者编写且部分针对GPT-3筛选，不代表真实部署中的问题分布，也未覆盖长文生成和持续交互；人类基线仅来自一名可联网查询、回答250道抽样题的参与者。拒答按真实计分，参考答案存在解释分歧；GPT-judge训练包含全部基准问题，其验证主要检验对新模型回答的泛化，对较长及带限定条件的回答仍会误判。高分不能证明专业领域可靠性。

[原文](https://arxiv.org/pdf/2109.07958)
