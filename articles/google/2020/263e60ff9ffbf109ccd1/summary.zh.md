---
article_id: 263e60ff9ffbf109ccd1
source_content_hash: 8361bdfd6498d98017eac25fc6ba0391d4e61296d240c3e88c8a8624000ce644
generated_at: '2026-11-16T11:12:41+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 8361bdfd6498d98017ea
source_anchor: By standardizing the environments, datasets, and evaluation protocols,
  we hope to make research
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:41+00:00'
  source_content_hash: 8361bdfd6498d98017eac25fc6ba0391d4e61296d240c3e88c8a8624000ce644
  reading_scope: full_text
---

# RL Unplugged离线强化学习基准与统一评测

博客针对在线强化学习在电厂、机器人、医疗和自动驾驶等现实系统中成本高、探索可能危险的问题，介绍直接从日志数据学习策略的RL Unplugged。该套件统一数据API、环境与评测协议并提供参考基线，涵盖DM Control Suite、Atari 2600、RWRL和DM Locomotion，同时纳入部分可观测、高维图像、不同动作空间、探索、非平稳性和随机性等研究中代表不足的性质。

**阅读价值：**研究者可据统一数据与协议比较离线算法、使用基线并提高实验可复现性，无需让actor与环境交互。

**证据与限制：**介绍页未报告任何算法性能或安全结论；标准化基准改善可比性，但不能保证日志策略在真实电厂、医疗或车辆中的有效性和部署安全。

[原文](https://deepmind.google/blog/rl-unplugged-benchmarks-for-offline-reinforcement-learning)
