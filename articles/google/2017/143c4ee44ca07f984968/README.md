# AlphaGo Zero：不依赖人类知识从零学起围棋

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-10-18

博客介绍发表于Nature的AlphaGo Zero：与之前版本不同，它不从人类棋谱学习，而是从随机落子开始仅通过自我对弈训练，使用单一神经网络结合搜索算法，迭代自我更新。官方报告称训练3天后以100:0击败此前战胜李世石的版本，40天后超越战胜柯洁的Master版本，Elo超过5000；训练中还发现了非常规策略与新定式。博客提出若类似技术能用于蛋白质折叠、降低能耗、寻找新材料等结构化问题，可能带来社会效益。

### 用途

了解'从零自我博弈'强化学习算法的关键设计（单一网络、无人工特征、无rollouts）及其实验结果，可作无人类先验学习方法的经典案例参考。

### 证据与限制

战绩与Elo数据为官方报告，限于围棋这一完全信息博弈；向蛋白质折叠等领域的推广为作者展望，文中未做实验验证。

[原文](https://deepmind.google/blog/alphago-zero-starting-from-scratch)
