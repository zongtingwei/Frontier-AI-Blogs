---
article_id: 89ed49981586ff9ca7d1
source_content_hash: d827b4e6659a6958a68f1a4ed82d8fe0b262383f4e00a8fac18b75c0806c35ae
generated_at: '2026-11-13T07:47:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d24642e800dc8
source_anchor: We iteratively search for new proofs and re-train our neural network
  on the newly discovered proofs
validation: schema, Chinese text, exact source anchor, source version
---

# 求解部分形式化数学奥林匹克问题

文章介绍面向 Lean 的神经定理证明器，通过语言模型生成证明步骤，并将新发现的证明加入训练数据。其“命题课程学习”人工收集难度不同且不附证明的命题，经过八轮搜索与再训练，官方报告 miniF2F 成绩由此前最佳的 29.3% 提升至 41.2%，并求解了部分 AMC12、AIME 题目及两道由 IMO 题目改编的问题。

**阅读价值：**为结合形式系统验证、语言模型搜索与分层难度训练数据的自动推理研究提供方法参考。

**证据与限制：**结果针对形式化命题及指定基准，不代表自动理解并解决任意自然语言竞赛题；作者明确表示只能偶尔解决高难题，远未达到优秀参赛学生水平。

[原文](https://openai.com/index/formal-math)
