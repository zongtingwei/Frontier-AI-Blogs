---
article_id: 0473ec8258ca80a9c907
source_content_hash: 539a9519d76c276eb73fd5f1f72eadbc342a1eb90f8b8ab09c30ca63eeda0466
generated_at: '2026-11-13T15:26:23+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 539a9519d76c276eb73f
source_anchor: The answer-changing ambient correction is the subtraction of ambient
  contribution from CXCL10,
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:26:23+00:00'
  source_content_hash: 539a9519d76c276eb73fd5f1f72eadbc342a1eb90f8b8ab09c30ca63eeda0466
---

# GeneBench-Pro 报告：环境 RNA 校正后的活化单核细胞 eQTL 估计

报告围绕24名供者、588个细胞和5个基因的模拟数据，估计活化单核细胞中CXCL10的每等位基因对数表达率比，展示环境RNA同时污染目标表达量和状态标记、技术分组又与基因型混杂的级联偏差。参考流程从空液滴估计环境表达谱，以假定无内源表达的HBB估算单细胞污染比例并扣除背景，通过IFI6、ISG15与LST1的组合分数识别活化细胞，再依据供者平均污染比例恢复两个不重叠的技术组，按供者汇总活化细胞的校正计数，以总UMI对数为偏置项、技术组为协变量拟合Poisson模型，得到系数−0.599956，区别于生成参数−0.65。消融中，保留原始目标计数得到−0.374，遗漏技术组得到−0.366，遗漏暴露量偏置项得到−0.090；原始标记使用自身尺度阈值2.5仍得到容差内的−0.590，但误用校正分数阈值1.2得到−0.477，说明关键是目标去污染和尺度一致的状态识别，而非强制校正所有标记。

**阅读价值：**可用于设计单细胞eQTL分析的诊断与敏感性检查，明确空液滴、污染代理、状态标记、供者级汇总和暴露量校正各自解决的问题，并提示常规年龄、性别等协变量不能替代数据中可识别的技术混杂因素。

**证据与限制：**报告描述的是模拟案例，嵌入提示中的真实实验说法不能作为实验来源证据；HBB内源表达为零及污染组清晰分离均属于本例条件。公开目标是有限样本估计值，容差为±0.050，不是生物学因果效应验证；校正计数可能为非整数，Poisson模型在此按对数链接估计方程解释，细胞级点估计接近也不意味着可将细胞视为独立供者。

[原文](https://cdn.openai.com/pdf/genebench-pro/activated-monocyte-eqtl-ambient-rna-correction.pdf)
