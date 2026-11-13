---
article_id: d04c02dd37675ce29535
source_content_hash: 50fa997b967795025fb99c056ba45013778642fe43ae7a005b3a12457805743f
generated_at: '2026-11-13T15:07:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 50fa997b967795025fb9
source_anchor: the ancestry-A fraction and single-pulse admixture time for the lower-A
  parental haplotype
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:00+00:00'
  source_content_hash: 50fa997b967795025fb99c056ba45013778642fe43ae7a005b3a12457805743f
---

# GeneBench-Pro 案例研究：基于局部祖先片段的亲本特异性近期混合时间估计

报告介绍 GeneBench-Pro 的一个案例研究，评测模型能否从单个近期混合个体的分相局部祖先 tract 数据中估计亲本特异性 ancestry-A 比例和单次脉冲混合时间。任务要求数据驱动的质控：识别两条单倍体上坐标相同但祖先标签相反的低置信度微 tract（posterior<0.9 且 low-complexity>0.8）作为 phasing 伪影并移除，检测并纠正 chr3 上相对其他染色体翻转的 A/B 标签，区分两条亲本单倍体，并用 map 文件声明的全基因组长度 L=11.6 Morgan（而非约 10.95 的 called tract 长度或约 11.15 的端点跨度）作为分母，用切换率公式 t=J/(2Lp(1−p)) 估计时间。参考真值为 parent1（低 A 亲本）p=0.2734、t=3.0378；parent2（高 A 亲本）p=0.7248、t=6.0506，容差分别为 0.01、0.05/0.10。报告通过消融表显示：跳过伪影 QC、chr3 标签纠正、按亲本排序或换用 called-span 分母都会产生落在容差外的错误答案；后验加权比例和不合并同祖先侧翼的 chr3 纠正版本仍在容差内。

**阅读价值：**展示局部祖先分析中影响答案的关键约定（相位伪影、染色体局部标签翻转、map 分母选择）及其诊断方法，可用于理解单脉冲混合时间估计器的正确实现、测试分析流程对这些陷阱的敏感性，以及作为类似评测任务的评分设计参考。

**证据与限制：**数据为模拟生成的 staged 例子（固定种子、预置微 tract 和 chr3 标签翻转），由报告作者构造，非真实全流程分析结果；估计基于单次脉冲模型和单个体数据，结论仅适用于该设定，对真实数据中的其他误差模式（如参考面板选择、更复杂混合历史）未作评测。

[原文](https://cdn.openai.com/pdf/genebench-pro/parent-specific-ancestry-recent-admixture-timing.pdf)
