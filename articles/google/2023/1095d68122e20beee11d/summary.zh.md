---
article_id: 1095d68122e20beee11d
source_content_hash: a1ebbc6b945cfdd7367b5e95c0aaff38577178766d467fde75d0bdff1977ccab
generated_at: '2026-11-16T15:43:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a1ebbc6b945cfdd7367b
source_anchor: far greater accuracy on protein-ligand interactions than state of the
  art docking tools
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:45+00:00'
  source_content_hash: a1ebbc6b945cfdd7367b5e95c0aaff38577178766d467fde75d0bdff1977ccab
  reading_scope: full_text
---

# AlphaFold-latest 开发版技术报告：蛋白-配体、核酸与共价修饰结构预测性能

该报告（2023年10月31日）介绍 Google DeepMind 与 Isomorphic Labs 团队开发中的新一代 AlphaFold 模型（报告中称 AlphaFold-latest），可联合预测蛋白质、核酸、小分子配体、离子及修饰残基的复合物结构，输入为聚合物序列与配体 SMILES，输出各重原子3D坐标及多层置信度。在 PoseBusters 基准（428个配体靶点）上配体对接成功率（RMSD<2Å）为73.6%，高于使用真实蛋白坐标的 Vina（52.3%）和 DiffDock（37.9%）。低同源性 PDB 评测集上，蛋白-蛋白界面正确预测率（DockQ>0.23）为78.1%（较 AlphaFold 2.3 提升9.2个百分点），抗体-蛋白界面为51.5%（提升30.3个百分点）；蛋白-DNA 接口 iLDDT 为61.0（≤1000残基复合物），超过 RoseTTAFold2NA；RNA 单链预测优于自动方法但略逊于有人工干预的 CASP15 最佳参赛者 AIchemy_RNA2。模型训练数据为截至2021-09-30的 PDB 结构，评测基于2022-05-01至2023-01-12发布的 PDB 结构并做低同源性过滤与聚类。

**阅读价值：**可用于了解 AlphaFold 第三代模型在配体对接、抗体-抗原复合物、蛋白-核酸界面和糖基化等共价修饰预测上的量化性能与置信度校准方法，为比较结构预测工具、设计评测方案或解读该模型能力边界提供基准数据。

**证据与限制：**这是仅含结果的研究进展报告，模型当时仍在开发中，未发布可用版本；配体基准使用了较早训练截止（2019-09-30）的单独训练模型；部分基线（Vina、DiffDock）使用真实蛋白坐标和口袋信息，评测条件不对等；大复合物蛋白-DNA 与蛋白-RNA 接口精度较低（iLDDT 分别为31.2和26.5）；结果基于计算评测，未涉及湿实验或临床验证。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/a-glimpse-of-the-next-generation-of-alphafold/alphafold_latest_oct2023.pdf)
