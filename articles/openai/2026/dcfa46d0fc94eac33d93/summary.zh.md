---
article_id: dcfa46d0fc94eac33d93
source_content_hash: c6dc2b91a4dc3d6be19c2a28191cb282e68ea58e993e04f1d58edbd8f941f92b
generated_at: '2026-11-13T15:06:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c6dc2b91a4dc3d6be19c
source_anchor: a much larger KIN1-mediated effect (−0.638492), and advance target=
  0
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:06:39+00:00'
  source_content_hash: c6dc2b91a4dc3d6be19c2a28191cb282e68ea58e993e04f1d58edbd8f941f92b
---

# GeneBench-Pro 案例研究报告：lncRNA 转录本依赖与局部位点效应的区分

该报告是 GeneBench-Pro 的一个基准案例研究技术报告，考察 CRISPRi 筛选命中的 lncRNA LINC473 的生长表型究竟源于 RNA 转录本还是邻近编码基因 KIN1 的局部位点效应。发布数据包括 80 条 pooled CRISPRi 向导计数（day-0/day-10、三个重复）、向导级局部表达读出、20 条转录本靶向 CasRx 跟进数据，以及 18 条向导的混合单导向 bridge 实验（LINC473、KIN1 等标签为合成基准名）。参考流程分三阶段：先用 4×MAD 残差诊断剔除六对 barcode-swap 计数（否则 KIN1 介导效应为 −0.497747），再拟合含 GC 超量与 KIN1 启动子核心（≤42 bp）校正项的局部线性模型，最后用 bridge 估计每板偏移（δA=−0.073999、δB=−0.041003、δC=−0.013987）校准 CasRx 并做双轴无截距回归。参考结果为 lncrna_specific_lfc=−0.048012、neighbor_mediated_lfc=−0.638492、advance_target=0，表明表型主要是局部位点效应而非转录本依赖。报告给出完整消融表，展示跳过任一步骤如何导致数值超差或决策翻转。

**阅读价值：**可用于理解 lncRNA CRISPRi 筛选结论解读中转录本与局部位点效应的混淆来源，以及 swap QC、GC 与启动子核心校正、跨板 bridge 校准等分析步骤对结果的实际影响；报告中的消融表可作为设计与检验同类高通量筛选分析流程的对照参考。

**证据与限制：**所有基因名为合成基准标签；数据由固定 RNG seed 的数据生成过程构造，参考值为可恢复估计而非真实生物学结论，属基准分析练习，结果不能外推为任何真实基因的疗效或因果证据。

[原文](https://cdn.openai.com/pdf/genebench-pro/crispr-target-validation-lncrna-transcript-or-genomic-locus.pdf)
