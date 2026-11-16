# AI辅助发现流体方程的新型不稳定奇点

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-09-18

DeepMind与多所高校研究者报告在三种流体方程中系统发现新的不稳定奇点族。IPM和Boussinesq方程里，表征爆破速度的λ随不稳定阶数呈清晰规律，提示可能存在位于同一线上的更不稳定解。方法将物理洞察嵌入PINNs，以方程残差训练，并采用二阶优化器和高精度框架逼近机器精度；最大误差被类比为把地球直径预测到几厘米内。

### 用途

展示如何以高数值精度和可解释方程约束搜索传统方法难以捕捉的解，为数学、物理和工程中的计算机辅助发现与证明提供参考。

### 证据与限制

不稳定奇点要求极精确条件，λ规律只支持更多解的猜想。文章没有声称找到Navier–Stokes奇点或解决相关千禧年难题，高精度结果本身也不等同于已完成严格证明。

[原文](https://deepmind.google/blog/discovering-new-solutions-to-century-old-problems-in-fluid-dynamics)
