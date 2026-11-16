---
article_id: 5d0940484fb887752689
source_content_hash: 6c90c38ab5d4cbd8a9e4aa4dd30303131dc5c333a28bd6e26ce5666272097e1f
generated_at: '2026-11-16T11:05:46+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6c90c38ab5d4cbd8a9e4
source_anchor: StarCraft is an interesting testing environment for current AI research
  because it provides a useful bridge
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:46+00:00'
  source_content_hash: 6c90c38ab5d4cbd8a9e4aa4dd30303131dc5c333a28bd6e26ce5666272097e1f
  reading_scope: full_text
---

# DeepMind与Blizzard宣布将StarCraft II开放为AI研究环境

博客记录2016年BlizzCon上DeepMind与Blizzard Entertainment宣布合作，将StarCraft II向全球AI和机器学习研究者开放。博客解释StarCraft对AI研究的价值：部分可观测、实时策略、经济管理、高维层级动作空间和需长期记忆与规划，与Chess、Go等完全信息博弈形成对比。双方开发的支持API包括脚本式单位控制和访问完整游戏状态，以及输出低分辨率RGB图像和特征层的图像接口，并计划创建递进难度的“课程”场景。

**阅读价值：**当时为AI研究者预告了一个新的复杂策略游戏研究平台，支持从脚本接口到像素输入的不同接入方式，可用于基准测试不同算法；环境预计次年向所有研究者开放。

**证据与限制：**博客发布时环境尚未正式发布，细节以后续官方文档为准；官方明确表示当时距离挑战职业玩家还很远。

[原文](https://deepmind.google/blog/deepmind-and-blizzard-to-release-starcraft-ii-as-an-ai-research-environment)
