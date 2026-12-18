# 用神经定理证明器求解部分形式化数学奥赛题

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-02-02

博客介绍 OpenAI 为 Lean 构建的神经定理证明器，采用 statement curriculum learning：手工收集不同难度的待证明命题（无需现成证明），迭代搜索新证明并重新训练模型，共迭代 8 次。该证明器在 miniF2F 基准上取得 41.2% 的新纪录（此前为 29.3%），并能闭合部分 AMC12、AIME 题目及 2 道改编自 IMO 的题目。

### 用途

了解如何用语言模型采样策略调用以应对形式化数学的无限动作空间，以及用辅助命题课程替代自我博弈的思路，对自动定理证明与课程学习研究有参考价值。

### 证据与限制

效果限于 miniF2F 及部分高中竞赛题，博客明确指出与顶尖学生表现仍有很大差距，只能偶尔而非稳定解出难题；结果基于当时报告，不代表当前系统能力。

[原文](https://openai.com/index/formal-math)
