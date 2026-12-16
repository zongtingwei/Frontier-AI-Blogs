---
article_id: 1b922ddf9e0b46f3ae3a
source_content_hash: cc83e9a951be9620436b99569be2c87b9e8f5f8ac098caa2d89965e67f41ba17
generated_at: '2026-12-16T04:06:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cc83e9a951be9620436b
source_anchor: we generalize both families by introducing a symmetry-breaking parameter
  into each of the
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:06:29+00:00'
  source_content_hash: cc83e9a951be9620436b99569be2c87b9e8f5f8ac098caa2d89965e67f41ba17
  reading_scope: full_text
---

# 打破stellarator对称性的解析三维MHD平衡解技术报告

报告（arXiv:2610.07304）构造了两个打破stellarator对称性的三维理想MHD平衡解析解族，推广了Landreman的两个stellarator对称解。第一族在Solov'ev平衡中加入z奇函数项再作水平拉伸，得到恒定旋转变换ι=2的解族，引入不对称参数τ0后磁轴水平投影变为椭圆并出现竖直相移，该族因无磁剪切且无磁阱而理想MHD互换不稳定。第二族在椭圆坐标解中将水平磁场的积分常数取复数，虚部τ1作为对称破缺相移，磁轴不变，旋转变换带剪切且随|τ1|单调下降并可反转剪切符号，该族按参数区域可满足或违反Mercier稳定性判据。报告还用压力重标度方法将两族解推广到各向异性压力，并用DESC求解器（version 0.17.3）对三个代表性配置做基准验证，误差随谱分辨率指数衰减。工作部分由Gemini 4代理辅助完成，所有推导经作者独立符号复核。

**阅读价值：**为VMEC、SPEC、DESC等三维MHD平衡求解器提供非stellarator对称区域的闭式验证基准，可直接用于测试求解器在完整非对称Fourier解空间中的收敛性；附录A的各向异性压力解可用于验证支持压力各向异性的求解器。

**证据与限制：**结果限于理想MHD静态平衡的解析构造与数值验证，不涉及真实等离子体实验；ι=2解族被证明无条件互换不稳定，仅作代码验证用途；sheared族的旋转变换方程（22）无闭式解，ι(ψ)依赖数值积分；Mercier稳定性分析仅给出参数区域的稳定性划分，不构成对实际装置设计的验证。

[原文](https://arxiv.org/pdf/2610.07304)
