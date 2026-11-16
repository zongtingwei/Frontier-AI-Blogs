---
article_id: a245276a46f4b45b7856
source_content_hash: a104a3a0a52589fd519eb2c72973774bc2aea3518f62e3f043877186b6be9a12
generated_at: '2026-11-16T15:46:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a104a3a0a52589fd519e
source_anchor: With AlphaProteo, we achieve 3- to 300-fold better binding affinities
  and higher experimental success rates than the best existing methods on seven target
  proteins
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:01+00:00'
  source_content_hash: a104a3a0a52589fd519eb2c72973774bc2aea3518f62e3f043877186b6be9a12
  reading_scope: full_text
---

# AlphaProteo技术报告：从头设计高亲和力蛋白结合剂

报告介绍Google DeepMind的AlphaProteo蛋白设计系统，由基于PDB结构和序列数据训练的生成模型（含AlphaFold预测蒸馏集）与筛选候选设计的过滤器组成，输入目标蛋白结构（可指定hotspot残基）即输出候选结合剂的结构和序列。报告对8个结构多样的靶蛋白（BHRF1、SARS-CoV-2 RBD、IL-7RA、PD-L1、TrkA、IL-17A、VEGF-A、TNFα）进行了湿实验验证：每个靶点经一轮中等通量酵母展示筛选（47-172个候选），7个靶点成功率为9%（TrkA）至88%（BHRF1），其中VEGF-A属首次获得计算设计结合剂；TNFα因平面极性界面未获成功。亲和力方面，4个靶点最优KD达80-960皮摩尔，3个靶点为低纳摩尔，总体最优为82 pM（IL7RA_70），7个靶点比以往最优设计好3-300倍。功能验证显示4个SC2RBD结合剂在中和实验中对SARS-CoV-2原始毒株EC50为89-300 nM，部分结合剂可中和BA.1、XBB.1.5或JN.1变异株；GDM_VEGFA_54在HUVEC细胞中抑制VEGFR2、ERK、AKT磷酸化，效果强于同浓度的bevacizumab。冷冻电镜（4.5-6.0 Å）和X射线晶体结构（GDM_VEGFA_71/VEGF-A，2.65 Å，binder Cα RMSD 0.78 Å）确认设计与实验结构一致。

**阅读价值：**为计算蛋白结合剂设计提供系统的实验基准数据：可据此对比AlphaProteo与RFdiffusion等方法的成功率与亲和力，参考其酵母展示筛选、HTRF/BLI亲和力测定、AF3基准过滤阈值（min pae interaction<1.5、ptm binder>0.8、rmsd<2.5）等实验与方法学细节，评估该方法对自身靶点设计的适用性。

**证据与限制：**实验仅验证8个靶点，且所有设计以目标蛋白晶体结构为输入；SC2RBD、PD-L1、TrkA曾用于模型开发，其成功率可能高估新靶点表现。KD测量主要用HTRF溶液相方法，部分对照值与文献BLI结果相差约10倍。细胞与病毒实验结果（VEGF信号抑制、SARS-CoV-2中和）限于特定体外体系，报告声明内容仅供研究用途、不用于临床，且不含机器学习方法细节；TNFα等平面极性界面靶点仍无法成功设计。

[原文](https://arxiv.org/pdf/2409.08022)
