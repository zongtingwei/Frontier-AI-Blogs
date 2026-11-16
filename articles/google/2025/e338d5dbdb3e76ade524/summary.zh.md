---
article_id: e338d5dbdb3e76ade524
source_content_hash: 51667ad8e43cf48a405ae1d6167bb29a1dc580ca2bf8088cf3045ae6f9bdc843
generated_at: '2026-11-16T15:43:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 51667ad8e43cf48a405a
source_anchor: be factored in less than a week by a quantum computer with less than
  a million noisy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:10+00:00'
  source_content_hash: 51667ad8e43cf48a405ae1d6167bb29a1dc580ca2bf8088cf3045ae6f9bdc843
  reading_scope: full_text
---

# Gidney 技术报告：用不到一百万噪声量子比特分解 2048 位 RSA 整数

报告由 Google Quantum AI 的 Craig Gidney 发布，更新其对量子分解 RSA-2048 的成本估计：2019 年与 Ekerå 合作的估计为 2000 万噪声量子比特、8 小时，本报告将物理量子比特需求降至约 90 万（报告按惯例记为一百万），代价是运行时间延长到约一周。方法上结合 CFS 2024 的近似剩余数算术（将模幂化为小素数剩余系上的截断点积，寄存器规模降为 O(log log N)）、Ekerå-Håstad 周期查找（输入寄存器约 n/2 量子比特）、叠加掩码容忍近似误差、窗口化查表，以及 yoked surface code 冷存储与 magic state cultivation 缩小魔态蒸馏区。关键数值：n=2048 时需约 65 亿 Toffoli 门、约 1409 个逻辑量子比特（含空闲热补丁共 1537 个）、每次 shot 约 12 小时、期望 9.2 次 shot，总计约 4.96 天。假设与前作相同：0.1% 均匀门错误率、表面码周期 1 微秒、控制系统反应 10 微秒、最近邻方形网格、均匀去极化噪声。报告认为在相同假设下难以再降一个数量级，并支持 NIST 迁移报告 2030 弃用、2035 禁用易受攻击系统的建议。

**阅读价值：**可用于了解当前量子分解 RSA-2048 成本估计的最低水平及其技术来源（近似剩余算术、yoked surface codes、魔态培育），为后量子密码迁移规划提供参考依据；附录提供参考 Python 实现与 Zenodo 代码资产，便于复现逻辑成本核算。

**证据与限制：**结果为理论成本估计与电路布局草案，非实验实现；部分步骤依赖未完全证明的假设（如随机搜索可找到低模偏差素数集、掩码失败率按 1/(1-S) 估计），部分成功率结论基于小规模 N 的 Monte Carlo 数值实验外推；成本对物理假设敏感，与采用不同成本模型的研究（如 active volume 架构）不直接可比；作者自述冷存储在高负载下的细节分析留作未来工作。

[原文](https://arxiv.org/pdf/2505.15917)
