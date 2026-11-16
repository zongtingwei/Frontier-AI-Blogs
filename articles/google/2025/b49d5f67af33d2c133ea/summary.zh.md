---
article_id: b49d5f67af33d2c133ea
source_content_hash: c51537d5b81676181fc7a6577ab2ee02c5cf82702bf0b56465939a27651c0bf4
generated_at: '2026-11-16T15:42:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c51537d5b81676181fc7
source_anchor: we present multiple new, unstable self-similar solutions for the incompressible
  porous media equation and the 3D Euler equation with boundary
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:54+00:00'
  source_content_hash: c51537d5b81676181fc7a6577ab2ee02c5cf82702bf0b56465939a27651c0bf4
  reading_scope: full_text
---

# 技术报告：用物理信息神经网络系统发现不稳定奇点（CCF、IPM、Boussinesq 方程）

该报告提出一个结合物理信息神经网络（PINN）与全矩阵 Gauss-Newton 优化器及多阶段训练的计算框架，用于发现流体方程中此前难以捕捉的不稳定自相似奇点。方法将各方程（CCF、带边界 IPM、带边界 Boussinesq）在自相似坐标下改写为稳态问题，通过网络架构嵌入对称性、无穷远衰减等数学结构，并同步优化缩放参数 λ；再对解做线性化谱分析以确定不稳定模数目。关键结果：首次系统发现多族不稳定奇点，包括 Boussinesq 方程的前三个不稳定解（报告称这是首次在无外力不可压缩流体方程中发现光滑不稳定自相似解），IPM 的三个不稳定解，以及 CCF 的第二不稳定解 λ2=0.4703，将 CCF 分数阶耗散奇性阈值推进到 α≤1/(1+λ2)≈0.68；CCF 稳定与第一不稳定解的 PDE 残差达 O(10^-13)，接近双精度机器精度。报告还给出经验公式 λn~1/(1.4187n+1.0863)+1（Boussinesq/Euler）和 λn~1/(1.1459n+0.9723)（IPM）。

**阅读价值：**可了解如何用 PINN 做高精度特解发现而非通用 PDE 求解：包括自相似坐标变换、解包络与对称性硬编码、全矩阵 Gauss-Newton 优化（kfac-jax 实现）、多阶段训练与 λ 的三种识别方法（梯度训练、λ 推断、漏斗推断）。发现的 λ 值和渐近公式可作为后续寻找高阶不稳定解的初始化参考；O(10^-13) 级精度满足计算机辅助证明的精度要求。

**证据与限制：**结果限于带边界的 CCF、IPM、Boussinesq 等方程，无边界的 3D Euler 与 Navier-Stokes 情形尚未解决；Boussinesq 第四不稳定解候选未经验证，λ 精度不可靠；CCF 的渐近关系尚未确立。报告声明不主张 PINN 在效率或速度上优于基准，仅为发现工具；达到计算机辅助证明所需精度因问题而异，相关严格证明 manuscript in preparation，尚未完成。数值结果本身不构成严格数学证明。

[原文](https://arxiv.org/pdf/2509.14185)
