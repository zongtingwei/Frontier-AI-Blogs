---
article_id: 0476e95e2f2b73384989
source_content_hash: 814f07a6b380d6363b640a52ebf3b649ff2222e93ff23b7d14da9c558bc9782f
generated_at: '2026-11-13T15:07:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 814f07a6b380d6363b64
source_anchor: AFR exon-deletion sensitivity is much lower than the EUR deletion sensitivity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:09+00:00'
  source_content_hash: 814f07a6b380d6363b640a52ebf3b649ff2222e93ff23b7d14da9c558bc9782f
---

# GeneBench-Pro 案例报告：DRX1 携带者筛查残余风险

该报告是 GeneBench-Pro 的一个案例研究，评估分析师能否将携带者筛查的检测证据转换为常染色体隐性 DRX1 疾病的残余生殖风险。任务分三阶段：第一阶段将靶点级检测行归约为样本级可报告携带类别（SNV A、DEL E10E11、FOUNDER H1），排除节段重复导致的缺失模拟并合并两个奠基者标记行；第二阶段用 2,320 个校准对照估计祖先、批次、类别特异的敏感度与假阳性率，其中 lot A17 批次 AFR 缺失敏感度仅 0.520，远低于 EUR 的 0.853；第三阶段对 AFR 筛查阴性者计算携带后验，并将伴侣携带率按完整的 500 行伴侣名册在（祖先、家族史、采集点、批次波次）16 个分层上标准化。数据来自 800 名筛查成人（AFR/EUR 各 400）、500 行伴侣名册和 13,196 条靶点级观测。报告释放的参考答案为：carrier_frequency_afr=0.100298、carrier_frequency_eur=0.077298、residual_carrier_risk_afr_negative=0.039644、partner_carrier_frequency_full_roster=0.279249、couple_reproductive_risk=0.002768（乘以 1/4 遗传因子）。报告同时给出约 30 个消融与捷径方案的数值对照，显示忽略缺失假阳性会使 AFR 频率膨胀至 0.186808，忽略批次波次分层会使伴侣频率降至 0.141382。

**阅读价值：**可作为遗传筛查数据分析教学与基准评测的范例：展示如何用独立校准对照做特异度去卷积、如何按奠基者单倍型相位合并标记行、以及如何对选择性检测完成率做全名册标准化；附带完整消融表可用于诊断常见分析错误及其数值后果。

**证据与限制：**该任务是模拟数据生成过程下的 released-data 估计量，不是真实临床人群参数；结论限于报告定义的靶点、批次和分层结构，不能直接推广到真实 DRX1 或其他基因的携带者筛查实践，也不构成临床建议。

[原文](https://cdn.openai.com/pdf/genebench-pro/drx1-carrier-screening-residual-risk-cnv-pseudogene-calibration.pdf)
