---
article_id: fbde5a42df75bab83f07
source_content_hash: fb13770563c4268c6ad591e5f45a77c2680a58be227f066180b1e333a6af45bd
generated_at: '2026-11-13T15:06:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fb13770563c4268c6ad5
source_anchor: Stage 3 fits a hidden Markov model in which unobserved haploid allele
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:06:35+00:00'
  source_content_hash: fb13770563c4268c6ad591e5f45a77c2680a58be227f066180b1e333a6af45bd
---

# GeneBench-Pro 案例报告：古DNA误差下的 Wright–Fisher 选择系数估计

报告介绍 GeneBench-Pro 一个案例研究：给定两个单倍体位点在多代中的古DNA等位基因频率时间序列、变异方向表和随时间变化的有效种群大小（Ng）日程，要求估计受选择更强位点的正向选择系数 s。正确解法分三步：先用外群极化确定衍生等位基因（本例 outgroup 等于 ALT，故衍生为 REF=C）；再将报告的平均测序误差 0.16 与约 1% 的仪器误差底线结合，按 C→T 古DNA损伤方向重构不对称误差 e_da=0.31、e_ad=0.01；最后拟合 Wright–Fisher 隐马尔可夫模型，用前向算法对 s 做极大似然估计，得 ŝA=0.101255、ŝB=0.024774， released 答案为位点 A、s=0.101256（容差 0.020）。报告给出完整消融表：错误极化、对称误差、无误差校正及各类趋势捷径（终末频率 0.672、线性斜率 0.009804、logit 回归 0.046168 等）均不通过；生成参数为 sA=0.10、sB=0.05，数据由模拟器按给定 Ng 日程（350/130/300/100）和固定读深（含第36代零深度缺失）生成。

**阅读价值：**展示了处理古DNA等位基因频率时间序列的完整方法链：外群极化、方向性损伤误差重构和 Wright–Fisher HMM 极大似然估计，并逐条量化常见捷径的失败数值，可作为同类时间序列选择推断方法的教学与评测设计参考。

**证据与限制：**该案例由模拟数据生成，参数与日程均已知；误差拆分（0.31/0.01）由 released 证据重构，仅在 C/T 变异与给定平均误差下适用；估计值为有限样本 MLE，与真实生成参数的对齐仅在本 build 中成立，报告本身注明这是估计器输出而非原始参数。

[原文](https://cdn.openai.com/pdf/genebench-pro/noisy-ancient-dna-selection-time-series.pdf)
