---
article_id: 96322b294d065cf6a4d9
source_content_hash: 4a596385d38bc061f989728067827768bf256b6a44e8f3d2ee22aaf692bc8fe5
generated_at: '2026-11-13T07:52:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c4ae0a508125d
source_anchor: We tackle the second and third problem by introducing an adaptive scheme
validation: schema, Chinese text, exact source anchor, source version
---

# 用参数噪声改善探索

文章介绍向策略网络参数加入自适应噪声，以产生跨时间更一致、仍依赖观察的探索行为。方法通过层归一化处理不同层的扰动敏感性，再根据动作空间中的变化幅度调整噪声尺度；官方报告 HalfCheetah 训练 20 个回合后，参数噪声策略得分约 3,000，传统动作噪声约 1,500。文章还说明重做实验后发现 DQN 的独立策略输出头并非必要，从而简化了实现。

**阅读价值：**为强化学习探索机制提供可对照的实现思路，也提醒研究者通过复验排除因早期缺陷而增加的不必要结构。

**证据与限制：**性能结果来自所列 Atari 与 MuJoCo 实验，不能保证普遍提升；跨时间一致性是作者对收益机制的解释，并非严格因果证明。

[原文](https://openai.com/index/better-exploration-with-parameter-noise)
