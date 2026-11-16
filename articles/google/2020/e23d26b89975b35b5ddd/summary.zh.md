---
article_id: e23d26b89975b35b5ddd
source_content_hash: 25ea461e19eea6f896a54c85be9e0caffe6f9175091275d5657b4048dbf79cde
generated_at: '2026-11-16T11:12:41+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 25ea461e19eea6f896a5
source_anchor: we optimise for throughput instead of latency
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:41+00:00'
  source_content_hash: 25ea461e19eea6f896a54c85be9e0caffe6f9175091275d5657b4048dbf79cde
  reading_scope: full_text
---

# DeepMind以Unity和dm_env_rpc构建可复现实验环境

博客介绍当时DeepMind选择Unity构建多样研究环境：其物理模拟、现代渲染、C#脚本、多平台运行和持续演进适合AGI测试，但团队未采用面向现有游戏的ML-Agents，而为大规模异构环境使用dm_env_rpc。与常规游戏不同，研究侧优化吞吐量而非延迟，可多实例并行并容忍垃圾回收停顿；dm_env_rpc规定环境与智能体的数据边界，再配合Docker封装预编译环境，以降低编译器或操作系统差异对复现的影响。

**阅读价值：**为选择仿真引擎、设计多实例RL数据接口和发布容器化环境提供工程依据，尤其适用于需要独立验证实验的团队。

**证据与限制：**文章是DeepMind自身工程选择的说明，没有给出Unity优于其他引擎的量化比较；容器化被描述为比单纯开源更可靠，但不等于消除全部复现差异或验证研究结论。

[原文](https://deepmind.google/blog/using-unity-to-help-solve-intelligence)
