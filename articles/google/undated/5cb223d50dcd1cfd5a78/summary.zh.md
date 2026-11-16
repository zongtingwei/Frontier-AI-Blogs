---
article_id: 5cb223d50dcd1cfd5a78
source_content_hash: 6fcd9734fb368c2887af852c0214c6e95546dd6bb5779ea404fc280a7fd6379a
generated_at: '2026-11-16T15:48:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6fcd9734fb368c2887af
source_anchor: "training a neural network on molecular data and\n   on fictitious\
  \ systems with fractional charge and spin. The resulting functional,\n\n   DM21"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:57+00:00'
  source_content_hash: 6fcd9734fb368c2887af852c0214c6e95546dd6bb5779ea404fc280a7fd6379a
  reading_scope: full_text
---

# DM21报告：用分数电子约束训练神经网络密度泛函

这份技术报告介绍 DeepMind 开发的密度泛函 DM21（DeepMind 21），目标是解决传统 DFT 近似因违反分数电子精确条件而产生的电荷离域与强相关误差。方法上，报告仅学习交换关联项，用 MLP 基于占据 Kohn-Sham 轨道的局域与非局域特征（密度、梯度、动能密度、局域 HF 交换能密度）预测增强因子，构成局域范围分离杂化泛函，并接入 PySCF；训练数据包括 1161 个主族分子反应（标签来自文献或 CCSD(T)/CBS 计算）、H-Ar 原子的 1074 个分数电荷（FC）与分数自旋（FS）约束样本，外加基于微扰理论的 SCF 梯度正则项（931 个体系），使泛函导数可用于自洽计算。结果方面，DM21 正确给出 FC 分段线性、FS 常数条件，改善带电分子解离、闭壳层拉伸与 DNA 碱基对电荷定域、压缩氢链自旋对称性、双自由基过渡态（如 bicyclobutane）等案例；在 GMTKN55 上 MoM 误差为 1.50 kcal/mol，优于最佳杂化泛函（如 PW6B95:D30 的 1.98），接近更贵的双杂化泛函；在 MB16-43 上误差低于 5 kcal/mol（ωB97X 超过 30，SCAN 约 15），QM9 上 MAE 为 1.66 kcal/mol，BBB 键解离基准为 13.20 kcal/mol（传统杂化为 52.90-70.28）。消融显示 FC 与 FS 数据共同对键解离和势垒改进必要；D3 色散校正对性能有贡献。

**阅读价值：**为 DFT 泛函开发提供可复用的机器学习框架参考：展示了如何把分数电荷/分数自旋等精确条件表达为训练数据、如何用 SCF 损失保证自洽收敛、以及一套含 BBB、GMTKN55、QM9 的评测流程与详细误差表；报告给出的消融（DM21m/mc/mu、无 D3 变体）可用于判断各类约束的边际贡献，代码与网络权重按报告发布于 DeepMind 研究仓库。

**证据与限制：**训练与评测集中于 H-Kr 主族化学，报告明确不建议在超出 Kr 的重原子上使用（62 个含重原子反应仅用赝势外推测试）；中性分子在中等键长处可能出现能量“驼峰”，需分数占据优化缓解；HOMO 能量与电离势仍有偏差，轨道能量需谨慎使用；GMTKN55 中存在 178 个与训练集重复的反应；部分案例（如 dehydro-Diels-Alder 过渡态）缺乏可靠高精度参考，报告对 DM21 的信任属于推断而非直接验证。

[原文](https://storage.googleapis.com/deepmind-media/papers/Data_Driven_Density_Functional_Design/data_driven_density_functional_design_unformatted.pdf)
