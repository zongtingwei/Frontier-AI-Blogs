---
article_id: dd8ff4760cc43f70cac0
source_content_hash: 0cbbabddb9e0dd6df8d257d52da5f9c3276bf9629c39ebdd95ed717675d99bca
generated_at: '2026-11-16T11:06:31+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 0cbbabddb9e0dd6df8d2
source_anchor: identify a very good policy faster than other baselines
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:31+00:00'
  source_content_hash: 0cbbabddb9e0dd6df8d257d52da5f9c3276bf9629c39ebdd95ed717675d99bca
  reading_scope: full_text
---

# A-OPS：主动式离线策略选择方法

DeepMind 博客介绍主动式离线策略选择（A-OPS），用于在离线强化学习训练出的一批候选策略中，以尽量少的真实环境交互选出最优策略。方法先用拟合 Q 评估（FQE）基于离线数据对每个策略打初始分，再用高斯过程（核基于策略动作的相似度）联合建模各策略回报，并以贝叶斯优化优先评估高预测性能、高不确定性的策略。在 dm-control、Atari、仿真和真实机器人环境中验证：真实机器人实验中从 20 个策略里找到接近零遗憾策略所需交互，约等于现行流程评估 2 个策略的代价。

**阅读价值：**为机器人等真实交互昂贵场景提供减少策略评估交互次数的具体方案；FQE 首次应用于真实机器人且与真实表现相关性好，代码和数据集已在 GitHub 开源，可直接试用。

**证据与限制：**验证限于博客列出的几类环境；高斯过程核假设动作相似的策略回报相似，该假设在策略行为差异大的场景可能不成立；具体节省幅度依环境和策略数量而定。

[原文](https://deepmind.google/blog/active-offline-policy-selection)
