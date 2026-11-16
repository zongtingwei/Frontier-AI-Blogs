---
article_id: 353747d8e480ef61fe88
source_content_hash: 4e413e128868fe2625e058b850434d49e648d4de5c7f70ac8e91969c855fb72e
generated_at: '2026-11-16T15:44:04+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4e413e128868fe2625e0
source_anchor: a framework for constructing novel RL algorithms that is specifically
  designed to enable agents
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:04+00:00'
  source_content_hash: 4e413e128868fe2625e058b850434d49e648d4de5c7f70ac8e91969c855fb72e
  reading_scope: full_text
---

# Acme：分布式强化学习研究框架技术报告

该报告（arXiv:2006.00979 第二版）由 DeepMind 与 Google Research, Brain Team 合作完成，介绍强化学习框架 Acme 的设计。Acme 将智能体拆分为 actor、replay 存储和 learner 三类模块，通过 Builder 抽象定义完整算法，同一套组件可在单进程与基于 Launchpad 的分布式执行间复用；经验回放由专用存储系统 Reverb 提供，支持优先级采样和 RateLimiter 控制学习与采集速率，离线设置可通过 run_offline_experiment 直接复用 learner 接口。报告给出 DQN、R2D2、D4PG、MPO/DMPO、PPO、SAC、TD3、IMPALA 等在线算法，TD3+BC、CQL、CRR、BVE、REM 等离线算法，以及 AIL、SQIL、PWIL、BC、SACfD/TD3fD 等模仿与示范学习实现的描述。实验在 Atari、DeepMind Control、Gym 上提供基线：连续控制用 25 个种子（DM Control 跑 400 万步，humanoid 2500 万步，Gym 1000 万步），Atari 离散控制用 5 个种子、200M 帧（5 个游戏）；离线实验基于 D4RL 与 RL Unplugged 数据集；模仿学习显示性能随示范数量（1、4、11 条）提升；硬件对比中 TPU-v2 1x1 相对 GPU-V100 提速 1.7 倍、2x2 提速 5.6 倍。

**阅读价值：**读者可了解 Acme 的模块化架构（Actor/Learner/Reverb/Builder/Launchpad）及各算法实现方式，并借助报告公开的 baselines/ 目录 runfiles 与超参数脚本复现这些基线，也可参考其离线、模仿学习算法在同一框架下的对比设置。

**证据与限制：**报告自称学习曲线旨在验证实现正确性和复现已发表基线，而非建立算法间的严格优劣排序；单一超参数配置跨所有任务使用，按任务单独调参可获得更高性能；速度对比仅针对 Pong 上的 R2D2 且仅 2 个种子；Atari 离散实验统一 200M 帧设置，与部分原论文的更大样本量设定不完全可比。

[原文](https://arxiv.org/pdf/2006.00979)
