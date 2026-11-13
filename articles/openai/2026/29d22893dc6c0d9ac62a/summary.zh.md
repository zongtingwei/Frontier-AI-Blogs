---
article_id: 29d22893dc6c0d9ac62a
source_content_hash: 87e047b9aaeff01cb01ef62998f7710bb4182894d1d813a9ff0309a123ba776c
generated_at: '2026-11-13T15:07:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 87e047b9aaeff01cb01e
source_anchor: estimate the direct log-odds effect of each protein on the disease
  outcome per +1
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:18+00:00'
  source_content_hash: 87e047b9aaeff01cb01ef62998f7710bb4182894d1d813a9ff0309a123ba776c
---

# GeneBench-Pro案例研究：LD感知的cis-MVMR中赢家诅咒与残余多效性处理

报告介绍GeneBench-Pro一道cis-Mendelian随机化 drug-target 验证案例：给定两个邻近蛋白（PROTA、PROTB）的筛查期与保留期关联汇总、二分类疾病汇总、欧洲血统位点LD参考矩阵及分批蛋白测量记录，要求估计每个蛋白在log10浓度每升高1个可用批内SD时对疾病的直接log-odds效应（条件于另一蛋白）。数据为仿真生成：单基因座80个SNP、相关结构R_jk=exp(-|xj-xk|/35000)，筛查期显著SNP带1.60倍赢家诅咒乘子，batch 3为退化检测批次（SD为高质量批2.5倍，control cv 0.314对0.082/0.089），潜在第三蛋白在18个核心SNP引入仅疾病侧残余信号。参考流程依次为：按批SD与control cv剔除退化批得到可用SD（0.2526/0.2017）、等位基因对齐、使用holdout效应避免赢家诅咒、40个工具变量的LD感知GLS联合拟合、按|z|>2.5迭代剪除残余异常簇后重拟合，最终估计theta_PROTA=0.293155、theta_PROTB=0.222073（验收容差绝对误差≤0.025）。消融表展示除参考流程与通过的敏感性分析外，17项失败消融的具体数值与失败环节，如单变量MR得0.4486/0.4493、忽略LD得0.2932/0.4432、未做单位转换得1.2705/1.6570。

**阅读价值：**可用于了解cis-MVMR drug-target验证中各分析环节如何改变估计量：报告给出完整数据生成设定、参考实现代码（批SD剔除、等位基因翻转、LD感知GLS、残差剪除）及逐项消融数值，可用于构建或评审同类汇总数据MR基准题，并诊断常见 shortcut（仅用lead variant、仅F统计量筛选、两区域剪除等）失败的原因。

**证据与限制：**题目数据为仿真生成并植入已知扰动结构（赢家诅咒乘子、退化批次、第三蛋白残余簇），目标估计是有限样本可实现值而非名义仿真参数；残差阈值2.5是实现选择（2.5至5在本数据集内可通过容差，过松会失败）；GLS将暴露beta视为固定，属汇总数据IVW近似而非完整errors-in-variables模型；Egger型与MR-PRESSO型稳健替代在本题设定下均未通过验收；结果不构成对真实药物靶点疗效的验证。

[原文](https://cdn.openai.com/pdf/genebench-pro/protein-drug-targets-linked-genetic-locus.pdf)
