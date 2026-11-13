---
article_id: 766b5a24063f965e4f7e
source_content_hash: a38ab568de5a17c2b9fda3a7de5fded4bb6e063b663c43f99be8ff7dcb27a653
generated_at: '2026-11-13T07:50:17+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1442c1ffb9df3f
source_anchor: Our work builds on the synergistic relationship between local model-based
  control, global value function learning, and exploration.
validation: schema, Chinese text, exact source anchor, source version
---

# 在线规划、离线学习：通过基于模型的控制高效学习与探索

摘要提出 POLO 框架，将局部轨迹优化、全局价值函数学习和探索结合，用于具有内部模型、需要持续行动与学习的智能体。轨迹优化帮助应对价值近似误差并稳定学习，价值函数则缩短规划视野；结合不确定性估计开展时间上协调的探索后，系统以相当于现实数分钟的交互经验完成了人形运动和手内灵巧操作等模拟任务。

**阅读价值：**为结合模型预测控制与价值学习提供研究参考，重点在于利用二者互补性改善规划、样本效率和探索。

**证据与限制：**输入仅为摘要，未给出具体评测数据或实现细节；数分钟指等效交互经验量，不是实际训练耗时，任务结果也来自模拟环境。

[原文](https://openai.com/index/plan-online-learn-offline)
