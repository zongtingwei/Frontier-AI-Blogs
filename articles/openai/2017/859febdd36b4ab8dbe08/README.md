# 学习合作、竞争与沟通

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-06-08

文章介绍多智能体算法 MADDPG，通过集中训练、分散执行，使智能体学习合作与竞争。训练时，每个智能体的独立 critic 可以访问所有智能体的观察和动作；测试时无需中央 critic，而是依据自身观察及对其他智能体行为的预测行动。官方报告，该方法在所测试任务中均优于 DDPG，并展示了协作追逐、信息传递和避免碰撞的行为。

### 用途

帮助理解多智能体训练中其他策略不断变化带来的困难，以及集中式 critic 如何为协作和通信提供更有效的学习信号。

### 证据与限制

证据限于文中模拟任务，未给出完整数值或统计细节；不能据此推断任意规模、任意真实环境中的多智能体系统都能稳定学习。

[原文](https://openai.com/index/learning-to-cooperate-compete-and-communicate)
