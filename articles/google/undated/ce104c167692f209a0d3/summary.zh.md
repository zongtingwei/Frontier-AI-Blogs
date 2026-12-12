---
article_id: ce104c167692f209a0d3
source_content_hash: 531ef23eeb09887d49731b89720624f5550f05a8768994ebff7b836d25607352
generated_at: '2026-12-11T03:19:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 531ef23eeb09887d4973
source_anchor: We present AlphaFold Kinome (AFK), adapted from AlphaFold 3 (AF3)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:19:22+00:00'
  source_content_hash: 531ef23eeb09887d49731b89720624f5550f05a8768994ebff7b836d25607352
  reading_scope: full_text
---

# AlphaFold Kinome（AFK）技术报告：基于结构预测跨物种丝氨酸/苏氨酸激酶信号

报告介绍AlphaFold Kinome（AFK）：在固定AlphaFold 3主干上加LoRA适配模块和16个预测头，从全长激酶与底物序列加Mg2+和ADP辅因子预测激酶—底物相互作用（KSI），输出排名与校准概率。训练数据来自GPS 6.0约1.5万条文献整理的人和小鼠Ser/Thr配对，并用自训练从细胞提取物质谱筛选补充约4,400条高置信配对，AI代理剔除可疑负样本。在617个held-out人类位点、372个激酶面板上，AFK将已知激酶中位排名（MTKR）降至12，优于PSSM（33）及序列模型KolossuS（44）、DARKIN（46）；ETD@10信任分层下最低层MTKR为51、最高层为5。零-shot跨物种测试中，AFK在裂殖酵母284个验证位点上MTKR为4/109；六个通路中恢复79%（33/42）标注的激酶—底物链接（随机约17%）。报告用类似敏感的ark1.as3等位基因加定量磷酸化蛋白质组学做体内验证：Ark1抑制导致14个蛋白上16个位点快速去磷酸化（11个为新发现），AFK对其中8个位点排名第一、13个进前五。报告还在AFDB发布覆盖人及五个模式生物的154.7百万条激酶—位点预测（548,045个位点、1,303个激酶）。

**阅读价值：**可用于查询人类及小鼠、果蝇、线虫、酿酒酵母、裂殖酵母磷酸化位点的上游激酶候选排名与置信分层（ETD@10、校准概率），为筛选实验提供假设和缩小候选激酶范围；ETD与质谱定位概率的相关性提示其可作为质谱发现中的正交质量控制；全激酶谱聚类可用于为功能未知蛋白生成功能假设（如CHERP剪接、VSIG10L细胞黏附等回顾性案例）。

**证据与限制：**AFK仅覆盖丝氨酸/苏氨酸激酶，未评测或发布酪氨酸激酶预测；推理时不建模非催化调控亚基（如cyclin介导的反式对接）；对序列差异大的低同源激酶预测较弱；预测的是生化兼容性而非体内必然发生，需结合细胞上下文和实验验证；部分表观假阳性可能是未注释的真实底物。Ark1验证仅限裂殖酵母有丝分裂场景；完整方法、代码与模型权重待正式同行评审发表后发布。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/Structure-based%20prediction%20of%20kinase%20signalling%20across%20evolution.pdf)
