# OpenAI 提出迭代放大（iterated amplification）用任务分解生成训练信号

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-10-22

博客介绍 OpenAI 提出的 AI 安全技术 iterated amplification：不依赖标注数据或奖励函数，而是由人类示范如何把大任务分解为更小的子任务，再逐步用上一阶段训练的 AI 解答稍大任务并以其结果作为训练信号，迭代构建出可完成高度复合任务的自动化系统。前提假设是人类虽无法直接完成或评判整个任务，但能识别任务的子组件并完成极小实例。实验上，团队在五个玩具算法任务（如 shortest path、union find）上放大算法化训练信号，结果显示其性能可与直接监督学习相当，尽管未使用真实标签。

### 用途

了解一种从零构建训练信号、面向超出人类直接评判能力任务的早期方法；文中说明了该方法与 expert iteration 及 debate 的区别，并给出五类任务的对比实验思路，可供研究 AI 安全与间接监督机制时参考。

### 证据与限制

该想法处于非常早期阶段，实验仅限于简单的玩具算法域，未使用真实人类作为训练信号（团队计划未来做），且目标是匹配而非超越监督学习性能；对超人类尺度实际任务的有效性尚待验证。

[原文](https://openai.com/index/learning-complex-goals-with-iterated-amplification)
