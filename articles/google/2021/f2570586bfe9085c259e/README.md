# 马尔可夫奖励的表达力研究

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-12-01

博客介绍DeepMind对Sutton与Littman奖励假设的初步系统研究：在有限环境中考察三类任务定义（可接受策略集合SOAP、策略序PO、轨迹序TO）能否被仅依赖同一状态空间的马尔可夫奖励函数表达。第一项结果证明存在环境-任务对（如网格世界中'顺时针或逆时针绕行一周'）无法被任何马尔可夫奖励表达；第二项结果给出一个可判定程序，判断给定任务是否可被表达并在可行时输出相应奖励函数。

### 用途

帮助理解标量奖励的表达边界，对奖励设计和奖励假设相关理论研究有概念参考价值。

### 证据与限制

结果仅限有限环境、马尔可夫奖励和特定的任务与表达力定义，博客明确表示推广到更一般情形仍是待解决问题。

[原文](https://deepmind.google/blog/on-the-expressivity-of-markov-reward)
