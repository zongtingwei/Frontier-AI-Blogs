# 学习建模其他智能体的学习过程

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-09-14

文章介绍 Learning with Opponent-Learning Awareness（LOLA），让智能体在更新策略时预测对手下一步学习，并主动影响该更新以提高自身未来收益。在迭代囚徒困境与硬币游戏中，研究报告出现互惠合作；方法既可使用对手策略，也可根据行为轨迹建立对手模型。文章同时指出，其较好表现依赖大批量和完整轨迹，计算与内存开销较高，对手建模版本还可能不稳定。

### 用途

帮助理解多智能体训练中如何显式考虑对手的学习更新，可作为研究自利合作与对手建模的算法参考。

### 证据与限制

合作结果限于文中博弈任务，不能等同于人类心智理解；对手建模误差、训练不稳定及资源成本限制了适用范围。

[原文](https://openai.com/index/learning-to-model-other-minds)
