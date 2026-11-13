---
article_id: 6c5ade233b3666fde04b
source_content_hash: 0600b90fba8fed9ae1f46233188fdd8d2925275c5d56051b27861d0375776b63
generated_at: '2026-11-13T06:22:47+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9a836ad3af45dc
source_anchor: BioMysteryBench consists of 99 questions from various fields of bioinformatics,
  written by domain experts.
validation: schema, Chinese text, exact source anchor, source version
---

# 使用 BioMysteryBench 评估 Claude 的生物信息学研究能力

文章介绍 BioMysteryBench，以真实生物数据构建99道具有可核验答案的任务，允许模型安装工具、访问指定数据库，并按最终答案而非分析路径评分。基准包含76道至少一名专家解出的任务和23道人类专家组未解出的困难任务，官方报告 Claude Mythos Preview 在后者上的解题率达到30%。分析指出，模型会结合既有知识与多种方法交叉验证，但先验知识也可能造成误判。

**阅读价值：**为生物信息学智能体评测提供参考：使用客观元数据或实验确认的答案、要求验证笔记本，并允许不同分析方法到达相同结论。

**证据与限制：**这是计算任务基准，实验或临床发现用于确定答案，并非模型开展了新的湿实验或临床验证；专家组未解出不代表所有人类均无法解答，验证笔记本也不保证任务能从零求解。

[原文](https://www.anthropic.com/research/Evaluating-Claude-For-Bioinformatics-With-BioMysteryBench)
