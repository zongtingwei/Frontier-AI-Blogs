---
article_id: ac8dce5bcc26079004f1
source_content_hash: 33e942d2335d99aa178b240e440fbf208e5a83c2e0fb4d1a0e6d47cc5ab1697d
generated_at: '2026-11-16T15:46:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 33e942d2335d99aa178b
source_anchor: We experimentally implement our scheme using up to 16 qubits in order
  to unbias
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:17+00:00'
  source_content_hash: 33e942d2335d99aa178b240e440fbf208e5a83c2e0fb4d1a0e6d47cc5ab1697d
  reading_scope: full_text
---

# 用量子计算机消除费米子量子蒙特卡洛偏差的技术报告（QC-AFQMC）

报告提出量子-经典混合算法 QC-QMC（以 AFQMC 实现称为 QC-AFQMC）：虚时演化主体在经典计算机上执行，量子处理器仅用 shadow tomography 估计量子试探波函数与随机波函数样本（Slater 行列式）之间的重叠，以此施加约束控制费米子符号问题并消除经典约束带来的偏差。实验在 Google 54 比特 Sycamore 处理器上完成，规模达 16 比特：8 比特 H4（STO-3G 与 cc-pVQZ 基组，120 轨道）原子化能达到化学精度（约 1 kcal/mol），且对电路噪声（CZ 门错误率约 0.5%）有韧性；12 比特 N2（cc-pVTZ，60 轨道）键拉伸中误差为 -2 至 1 kcal/mol，优于 CCSD(T)（最大 14 kcal/mol 偏差）和经典 AFQMC；16 比特金刚石模型也较经典 AFQMC 有改进。算法还支持以少量比特处理活性空间、经典补充虚拟关联能且无额外测量开销。

**阅读价值：**可了解如何将量子处理器嵌入 AFQMC 作为约束求解器、shadow tomography 估计波函数重叠的具体实验实现，以及活性空间外加虚拟关联能、噪声韧性等工程细节，适合量子化学模拟算法设计者与希望评估 NISQ 时代基态计算路线的研究者参考。

**证据与限制：**结果基于 Google 当时报告的 Sycamore 实验与小规模体系（最多 16 比特、120 轨道），未实现对现有经典方法的实际量子优势；shadow tomography 的经典后处理含指数开销，重叠值随体系增大指数衰减带来测量开销问题；CCSD(T)、AFQMC 等对比仅在所报基准体系与基组内成立；量子优势讨论（附录 F）属前瞻分析而非实验结论。

[原文](https://arxiv.org/pdf/2106.16235)
