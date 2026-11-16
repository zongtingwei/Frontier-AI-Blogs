# AI玩桌游Diplomacy：协商、违约与惩罚机制研究

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-12-06

DeepMind 博客介绍发表于 Nature Communications 的研究，以七人谈判桌游 Diplomacy 为沙盒研究AI智能体的沟通与协作。团队为无沟通智能体加入合同谈判协议（互提案协议和提案-选择协议），基于纳什议价解和蒙特卡洛模拟寻找互利协议，使谈判智能体显著胜过无沟通基线。研究发现简单和条件违约者能显著胜过诚实的谈判者；引入 Binary 和 Sanctioning 防御智能体后违约优势被降低，其中 Sanctioning 智能体促使 Learned Deviator 履行超过99.7%的合同。

### 用途

展示用游戏沙盒研究AI智能体协作、信任与承诺保持的实验设计，可为多智能体协商机制和防止协议违约的研究提供方法参考。

### 证据与限制

结论基于 Diplomacy 游戏环境中的模拟实验，属于参考价值，不能直接等同于真实世界中人类协作或AI系统的行为；博客也指出当制裁行为有代价时合作可能被逐渐侵蚀，或需信任声誉系统等补充机制。

[原文](https://deepmind.google/blog/ai-for-the-board-game-diplomacy)
