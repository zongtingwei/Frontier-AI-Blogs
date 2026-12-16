---
article_id: f7f2780be8836389c165
source_content_hash: 68a1820c4c494a625e79fee1383e72baea4c932bdc754d63e9d11cfab02f86c3
generated_at: '2026-12-16T04:07:30+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 68a1820c4c494a625e79
source_anchor: at V = 0 it is thermally stable below a critical temperature Tc > 0
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:07:30+00:00'
  source_content_hash: 68a1820c4c494a625e79fee1383e72baea4c932bdc754d63e9d11cfab02f86c3
  reading_scope: full_text
---

# 三维鲁棒被动量子存储器 Part I：热稳定性与零温微扰稳定性技术报告

该技术报告（Part I）研究三维几何局域、有界度数量子多体系统能否被动保护编码量子信息这一Kitaev以来长期悬而未决的问题。作者在Balasubramanian、Davydova与Lin（BDL）多尺度焊接码架构基础上，改用每层三个水平层（而非两层）的圆柱-星形替换 gadget，构造出有界几何的三层焊接稳定子码族（校验权重≤8、相互作用范围8、单位球密度≤6.6×10^10），并沿微扰-温度相图的两条边界轴独立证明稳定性：(1) V=0、0<T<Tc 时，Gibbs态与Markovian Davies热浴下实现宏观自由能垒 ΔF=Ω(N^η) 与拉伸指数型记忆寿命 τ=exp(Ω(N^η))；(2) T=0、对超多项式衰减的任意弱量子微扰 V（耦合强度≤J0），保持 Ω(1) 体谱隙（ΔE≥1/2）、超多项式小的基态劈裂，以及准局域缀饰逻辑观测量在封闭系统演化下超多项式长的记忆寿命。核心工具包括：线性放大的 Relative Cone Acyclicity（RCA）松弛局部拓扑序判据、尺度匹配粗粒化、仅传递综合征与单个逻辑比特的多尺度簇译码器（避免物理错误链级联）、带限谱滤波与准绝热延拓的中心球望远镜展开。主要定理7.5的存在性结论已在 Lean 4 中机器验证；正温度与微扰同时作用的内部区域（T>0, V≠0）留待Part II。

**阅读价值：**为理解三维自纠正量子记忆的理论极限提供了一份严格的边界轴证明：读者可从中学习线性化TQO-2（RCA）如何替代常数邻域判据、尺度匹配粗粒化如何避免半径固定点膨胀、综合征-only译码器如何规避层-0顶点游走导致的多尺度错误链不连续性，以及准绝热延拓+谱隙自举的标准微扰稳定性技术栈；附录A的Lean 4形式化映射表为机器验证量子多体定理提供可审计的参考范例。

**证据与限制：**结论为存在性证明而非可实施方案：坐标去拥挤依赖随机Lovász Local Lemma与规模因子 Λ=5.4×10^24，单位球密度上限6.6×10^10，复合格点局域维度 dloc = 2^(6.6×10^10)（约为10^(2×10^10)量级，无法分解到自旋-1/2子格），临界逆温度 βc≳10^51，屏障指数 η≈1.19×10^-3（使 (L^3)^η=10 需 L~10^281），物理可实现性存疑。零温结果仅适用于超多项式衰减 f∈Dsuper 的微扰，有限程正温度微扰的完整相图（T>0, V≠0）由Part II处理且本文未证明。热浴限制在满足KMS细致平衡、有界耦合速率的单点Davies生成元。Lean形式化仅覆盖两个挑战定理的存在性路径，非逐条等价于论文全部陈述。

[原文](https://arxiv.org/pdf/2611.21749)
