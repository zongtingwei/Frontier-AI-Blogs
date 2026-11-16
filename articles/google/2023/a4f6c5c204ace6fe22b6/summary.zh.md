---
article_id: a4f6c5c204ace6fe22b6
source_content_hash: d990f166f83505c344e18ee0ecc2bb46dab790685247e6ac8223a3f64896547d
generated_at: '2026-11-16T15:43:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d990f166f83505c344e1
source_anchor: scientifically interesting and classically intractable stopping power
  calculations can be quantum simulated with roughly the
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:50+00:00'
  source_content_hash: d990f166f83505c344e18ee0ecc2bb46dab790685247e6ac8223a3f64896547d
  reading_scope: full_text
---

# Quantum computation of stopping power：面向惯性聚变靶设计的阻断功率量子计算资源评估报告

该报告提出在容错量子计算机上以第一性原理计算材料阻断功率（stopping power，即带电粒子穿过材料时被吸收动能的速率）的协议，服务于惯性约束聚变（ICF）靶设计相关的温稠密物质（WDM）模拟。方法采用电子与投影粒子的第一量子化平面波表示，将投影粒子作为量子动力学自由度处理以避免含时哈密顿量模拟；初始电子态取自 Mermin Kohn-Sham DFT 的 Slater 行列式热系综采样，投影粒子为高斯波包，时间演化分别用 qubitization/QSP 和八阶乘积公式实现，并比较 Monte Carlo 采样与 Kothari-O'Donnell 海森堡标度两种动能估计策略。报告给出三个 ICF 相关体系（α 粒子+氢、质子+氘、质子+碳）的资源估算：完全收敛的 α 粒子-氢体系约需 10^17（QSP）或 10^15（乘积公式）个 Toffoli 门与约 10^3 逻辑量子比特，约相当于 FeMoCo 等分子量子模拟的一百倍 Toffoli 开销；缩减到基准规模（29 粒子）可降至约 10^13 Toffoli 门。

**阅读价值：**为评估容错量子计算在 WDM/ICF 相关实时电子动力学模拟上的具体代价提供了首个常数因子级资源基线，其块编码扩展方法可复用于其他混合非 Born-Oppenheimer 第一量子化模拟；缩小规模的方案可作为检验 TDDFT 等经典近似方法精度的量子基准测试设计参考。

**证据与限制：**本报告仅为理论资源估算与算法协议设计，未在任何量子硬件上执行，也未产出新的阻断功率物理数据；采样开销分析依赖简化假设（如波包方差不变、热系综采样开销被可观测量方差覆盖），完整的有限温度初始态采样成本留待后续工作；报告自述资源估算偏高且乘积公式上界较松，未来算法改进可能显著降低成本。

[原文](https://arxiv.org/pdf/2308.12352v1)
