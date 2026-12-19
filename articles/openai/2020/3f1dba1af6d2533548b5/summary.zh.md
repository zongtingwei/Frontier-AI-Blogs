---
article_id: 3f1dba1af6d2533548b5
source_content_hash: 165216cb7ad5097fb8f929dc7490a1811fe27a96da5046acdd715757be6771a9
generated_at: '2026-12-19T06:39:11+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: 165216cb7ad5097fb8f9
source_anchor: Participants will attempt to maximize agents’ performance using a fixed
  number of environment interactions.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:39:11+00:00'
  source_content_hash: 165216cb7ad5097fb8f929dc7490a1811fe27a96da5046acdd715757be6771a9
  reading_scope: full_text
---

# Procgen 与 MineRL：NeurIPS 2020 强化学习竞赛

博客介绍 OpenAI 与 AIcrowd、卡内基梅隆大学和 DeepMind 共同组织的两项 NeurIPS 2020 竞赛。Procgen 竞赛要求参赛者在固定环境交互次数内提升智能体表现，评测覆盖16个公开环境和4个秘密测试环境，重点考察样本效率与泛化。MineRL 竞赛要求系统结合超过6000万帧人类演示，在800万模拟器样本和单 GPU 训练4天的限制下，从原始像素出发在 Minecraft 中获取钻石。

**阅读价值：**可用于了解两类强化学习竞赛的任务设置、资源约束及评测思路：前者适合比较多环境泛化与样本效率，后者适合研究如何利用人类演示减少模拟器交互。

**证据与限制：**这是当时发布的竞赛公告，不报告2020年竞赛成绩或算法效果；文中铁镐成绩属于2019年竞赛。具体轮次、反过拟合措施和复训约束细节需查阅原竞赛页面，当前报名及规则状态未说明。

[原文](https://openai.com/index/procgen-minerl-competitions)
