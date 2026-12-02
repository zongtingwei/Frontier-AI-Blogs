---
article_id: 8b34079a68046c04309b
source_content_hash: 5e953781711a84eaf38a2c872fa6804c30d2602d086ebaaed897112d4180bfa4
generated_at: '2026-12-02T01:35:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5e953781711a84eaf38a
source_anchor: All 19 tasks come from active problems our laboratory scientists tackle
  in their daily work
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:35:45+00:00'
  source_content_hash: 5e953781711a84eaf38a2c872fa6804c30d2602d086ebaaed897112d4180bfa4
  reading_scope: full_text
---

# HyBioBench：基于真实生命科研任务的 AI Agent 基准

腾讯混元与腾讯 AI for Life Sciences Lab 官方介绍 HyBioBench，一个由实验室真实科研问题构建的 Agent 基准，含 19 个任务，覆盖微生物与基因组学、单细胞与空间组学、蛋白结构与相互作用、遗传变异与临床医学、药物与小分子建模五个领域。基准分两条赛道：13 个端到端科研任务以专家参考解设定通过门槛（主指标与所有生物学子指标同时达标），6 个专项任务采用连续指标；所有任务打包为开源 Harbor 格式，统一 Claude Code 环境下每任务 5 次独立运行，共 665 次有效运行。结果显示 GPT-6 Astra 与 GPT-6.1 Sol 在端到端任务上单次通过率最高（78.5%、72.3%），Hy4 为 50.8%，成本仅为 GPT-6 系列的五分之一至二十分之一；案例分析表明差距集中在从零编写 3D 物理算法、跨供体解剖定位和小开发集抗过拟合能力。

**阅读价值：**可用于了解生命科学 Agent 能力评估的任务设计、评分协议（R-2σ 通过门槛、低同源性划分训练测试集）与七款前沿模型的实际表现对比，为选择研究助手型模型、判断哪些干实验环节可自动化（如 ADMET 建模、空间表达预测）提供参考。

**证据与限制：**结果为官方博客自报的基准评测，全部为干实验计算任务，未涉及湿实验或临床验证；任务源自腾讯实验室自身研究，通过率与专家门槛设定依赖其内部专家参考解；模型成绩为特定运行环境和推理强度下的单点结果，存在运行间方差，不能直接推广到其他科研场景。

[原文](https://hunyuan.tencent.com/hybiobench)
