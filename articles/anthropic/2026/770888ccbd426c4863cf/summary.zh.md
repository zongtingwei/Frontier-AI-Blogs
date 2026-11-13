---
article_id: 770888ccbd426c4863cf
source_content_hash: 61e393eee0d12d528468ab94bd86fd51662b7b3cf3170c10619bd1cecbb84c40
generated_at: '2026-11-13T07:04:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ef32a280df29c5
source_anchor: no technique reliably performs well on the 3 challenges.
validation: schema, Chinese text, exact source anchor, source version
---

# 无监督知识引出安全性的三项挑战与两种改进方向

研究针对无监督知识引出与由易到难泛化，构建压力测试考察显著但无关真值的特征、训练集类别失衡，以及应表达不确定性的任务。作者使用 Llama 3.1 基础模型比较提示和线性探针方法，并尝试集成预测器、结合无监督与简单任务监督信号。新方法偶有改善，但没有一种能稳定应对全部挑战，部分方法会把政治倾向或数据来源误当成目标概念。

**阅读价值：**为缺少可靠标签的模型监督研究提供压力测试设计参考，提示评估应覆盖稀有失败、混淆特征与置信度失准。

**证据与限制：**实验未覆盖 SFT、弱到强泛化或蓄意干扰引出过程的模型；部分混合数据存在不现实的分布差异，不能据此否定所有无监督方法。

[原文](https://alignment.anthropic.com/2026/challenges-hopes)
