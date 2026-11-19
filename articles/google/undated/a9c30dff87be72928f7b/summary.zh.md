---
article_id: a9c30dff87be72928f7b
source_content_hash: d90b3333824438adb56b41f20108a7cb5af07fb950c07d9a84517a11b8de16bc
generated_at: '2026-11-19T05:50:33+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d90b3333824438adb56b
source_anchor: Why is Posterior Sampling Better than Optimism for Reinforcement Learning?
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:50:33+00:00'
  source_content_hash: d90b3333824438adb56b41f20108a7cb5af07fb950c07d9a84517a11b8de16bc
  reading_scope: full_text
---

# 后验采样为何优于乐观主义强化学习：PSRL理论与实验报告

该报告（Osband 与 Van Roy，ICML 2017）系统比较后验采样强化学习（PSRL）与基于不确定性乐观主义（OFU）的算法如 UCRL2。报告证明 PSRL 可视为“随机乐观”算法：定理1表明在贝叶斯期望后悔意义上，PSRL 的性能可匹配任何标准 OFU 算法（至多差常数因子2），且计算代价仅为求解单个已知 MDP。报告指出 OFU 算法因矩形置信集在状态数 S 和时域 H 上产生松散标度，并论证统计上匹配 PSRL 的 OFU 算法可能计算上不可解。报告进一步证明 PSRL 在有限时域回合式 MDP 中达到 Õ(H√(SAT)) 的贝叶斯后悔界（H 为时域、S 为状态数、A 为动作数、T 为时间），改进此前对任何 RL 算法的 Õ(H√(S)AT) 界；并猜测 PSRL 可达 Õ(√(HSAT))，该界尚未被证明。实验部分用链式 MDP（N=2到100，最多一千万回合，十个随机种子）和估计实验对比 UCRL2、Gaussian PSRL 与 PSRL，实证标度分别与 Õ(HSAT)、Õ(H√(SAT))、Õ(√(HSAT)) 预测一致；附录还比较 BEB、BOLT 等算法并检验先验敏感性。

**阅读价值：**可用于理解 PSRL 相对 UCRL 类算法在统计与计算效率上的优势来源，包括随机乐观性的理论框架、矩形置信集导致松散标度的几何解释，以及链式 MDP 探索基准的实验设计；附录中的对比算法（BEB、BOLT、Optimistic PSRL、置信集缩放等）可作为表格型 RL 探索研究的实验参考。

**证据与限制：**理论结果限于有限时域回合式表格 MDP 的贝叶斯期望后悔，折扣与无限时域情形未分析；报告强调所分析的有限表格设定对多数实际问题并非合理模型，实用场景需状态泛化，作者未证明猜测中的 Õ(√(HSAT)) 界；实证结果基于特定链式与估计用 MDP 和少量算法实现，不能直接推广到深度强化学习或其他环境；Bartlett & Tewari 原有下界证明存在错误，最强正确下界为 Ω(√(HSAT))。

[原文](https://arxiv.org/pdf/1607.00215)
