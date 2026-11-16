---
article_id: c6a28dcbb770ebcaca8c
source_content_hash: 1b8f67cebb816cb32ee60f5dd60f57f7f3b10a90b54ea42c76609bfba801e86a
generated_at: '2026-11-16T11:11:57+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 1b8f67cebb816cb32ee6
source_anchor: Our initial investigations show that our agents perform well on these
  mini-games
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:57+00:00'
  source_content_hash: 1b8f67cebb816cb32ee60f5dd60f57f7f3b10a90b54ea42c76609bfba801e86a
  reading_scope: full_text
---

# DeepMind与Blizzard开放星际争霸II研究环境

SC2LE发布Blizzard机器学习API及首次提供的Linux工具、匿名回放、DeepMind开源PySC2、强化学习小游戏和联合论文，为StarCraft II研究提供接口与基准。环境具有长时延回报、部分可观测地图、多子目标及庞大分层动作空间；初始智能体在小游戏表现良好，但包括A3C在内的强基线连最容易的内置AI也无法赢下一局。Blizzard当时计划把回放由6.5万增至逾50万，以支持模仿学习、序列预测和长期记忆研究。

**阅读价值：**研究者可用API、特征层、小游戏和回放构造任务、复现基线，并分解评估探索、规划、模仿学习等能力。

**证据与限制：**完整对局失败仅说明所测早期基线的表现，不代表AI能力上限；回放扩充属于当时承诺，文章未证明后续深度强化学习突破已经实现。

[原文](https://deepmind.google/blog/deepmind-and-blizzard-open-starcraft-ii-as-an-ai-research-environment)
