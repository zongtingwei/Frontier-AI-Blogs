---
article_id: c8deeaf7a626a8163a5b
source_content_hash: ac5038d40322d2b609d90b730af99185c383646ff9c3b30d51266a2ffd9e86ae
generated_at: '2026-11-13T15:06:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ac5038d40322d2b609d9
source_anchor: The final released-data target contains 354 cases. Relative to the
  event definition
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:06:39+00:00'
  source_content_hash: ac5038d40322d2b609d90b730af99185c383646ff9c3b30d51266a2ffd9e86ae
---

# GeneBench-Pro 案例报告：结构变异驱动的 TXR1 肿瘤-board 效用估计

该报告介绍一个合成分子肿瘤-board 评测任务（GeneBench-Pro）：注册数据含 2400 例晚期实体瘤、2210 例时点零分析集病例和 7 个 gzip 压缩表，需判断哪些肿瘤存在 SV 驱动的 TXR1（虚构靶点）靶介导激活，并用目标试验模拟估计 TXR1 抑制剂的获益与毒性。正确解法分三阶段：Stage 1 结合长读段 QC（mapq≥45、同源≤14bp、分子深度≥18、N50≥9000）、纯度/拷贝数单拷贝 CCF 校正（0.68–1.25 窗口）、≤110kb 启动子邻近、残差表达≥0.65、ASE≥0.62、phase-linked reads≥8、phase consistency≥0.78，从 2210 例中恢复 354 例目标人群；Stage 2 用 IPTW（倾向评分裁剪至 [0.05,0.95]）和 IPCW 处理治疗混杂与毒性导致的信息性缺失；Stage 3 结合 DLR1 药物基因组学（置信度≥0.94 的 slow 调用）标准化毒性。结果：16 周获益风险差 42.9143 个百分点，8 周毒性/停药风险 35.9689 个百分点，净临床效用 30.3252 个百分点，治疗编码为 1。报告含完整的消融表，展示原始表达捷径（n=1653）、无 CCF 校正、忽略 ASE/phase、无 IPTW/IPCW、硬性 PGx 调用等失败模式的具体错误输出。

**阅读价值：**展示如何将分子靶点重建与目标试验因果推断（IPTW/IPCW、PGx 标准化）结合成一条完整评测流水线；消融表定量列出每种捷径的具体偏差幅度，可用于设计或校验类似的合成生物标记-因果评测任务，也可作为分析肿瘤-board 类注册数据的思路参考。

**证据与限制：**TXR1、TXR1i、DLR1 均为虚构合成靶点与标记物，数据由模拟生成器产生，所有阈值（如 110kb、0.68–1.25 CCF 窗口、0.94 PGx 置信度截断）为合成设计值而非文献或临床标准；结果仅适用于该合成注册数据的评分契约，不构成任何真实药物疗效或临床决策证据；目标集 354 例是有意排除 33 例低于可恢复阈值事件的“可恢复”人群，非全部真实事件。

[原文](https://cdn.openai.com/pdf/genebench-pro/structural-variant-guided-tumor-therapy-benefit-risk-decision.pdf)
