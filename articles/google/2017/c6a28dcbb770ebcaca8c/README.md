# DeepMind与Blizzard开放星际争霸II研究环境

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-08-09

SC2LE发布Blizzard机器学习API及首次提供的Linux工具、匿名回放、DeepMind开源PySC2、强化学习小游戏和联合论文，为StarCraft II研究提供接口与基准。环境具有长时延回报、部分可观测地图、多子目标及庞大分层动作空间；初始智能体在小游戏表现良好，但包括A3C在内的强基线连最容易的内置AI也无法赢下一局。Blizzard当时计划把回放由6.5万增至逾50万，以支持模仿学习、序列预测和长期记忆研究。

### 用途

研究者可用API、特征层、小游戏和回放构造任务、复现基线，并分解评估探索、规划、模仿学习等能力。

### 证据与限制

完整对局失败仅说明所测早期基线的表现，不代表AI能力上限；回放扩充属于当时承诺，文章未证明后续深度强化学习突破已经实现。

[原文](https://deepmind.google/blog/deepmind-and-blizzard-open-starcraft-ii-as-an-ai-research-environment)
