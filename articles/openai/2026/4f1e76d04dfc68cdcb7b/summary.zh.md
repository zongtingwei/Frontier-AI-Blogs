---
article_id: 4f1e76d04dfc68cdcb7b
source_content_hash: 5dd7ab64839bdd2460819d814887fd50f2cd3c0364bc56c9f520e0f681657cba
generated_at: '2026-12-15T06:21:47+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5dd7ab64839bdd246081
source_anchor: "a benchmark of\n        100 tasks spanning map reconstruction, atomic\
  \ model building, and local resolution\n        improvement across diverse complexes"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T06:21:47+00:00'
  source_content_hash: 5dd7ab64839bdd2460819d814887fd50f2cd3c0364bc56c9f520e0f681657cba
  reading_scope: full_text
---

# CryoAnalysisBench技术报告：GPT-6.2 Astra自主完成冷冻电镜数据分析评测

报告由Ligo Biosciences与OpenAI于2026年12月10日发布，介绍CryoAnalysisBench：包含100个任务的基准，覆盖密度图重建、原子模型构建和局部分辨率提升，样本覆盖各类对称性、40 kDa至8 MDa质量、 deposited 分辨率1.54至10.5 Å。智能体在隔离容器中运行，默认无网络和专业软件，输出以专家 deposited 图谱或模型为参照打分。结果显示GPT-6.2 Astra在高对称或大质量样本上接近或达到专家水平：20S proteasome重建达2.03 Å（专家2.10 Å，3.5小时），apoferritin、β-galactosidase、70S ribosome等分辨率在专家0.1 Å以内；无RELION时高于0.8奖励的结构数量是使用RELION时的两倍，时间约为一半。原子模型构建中位耗时2.5小时，Astra平均奖励0.76，72%的Cα原子在专家模型0.5 Å内；配合Coot平均奖励升至0.90，主要改善几何指标。边界方面，低对称（C1中位奖励0.37）和小分子量（低于100 kDa无成功案例，reward均低于0.5）性能显著下降；超过60%任务Astra的提交与 deposited 图谱几无相似，常保留垃圾颗粒类；TRPV2案例显示其拒绝更优初始模型且从不恢复；无Coot时27/30任务上碰撞、rotamer与Ramachandran离群多于专家，KSR–MEK案例暴露其不考虑氢原子占位的问题。报告亦指出尚未测试具显著异质性的复合物。

**阅读价值：**可用于了解AI智能体在冷冻电镜端到端数据分析上的实际能力与失效模式：报告给出逐任务奖励分解、分辨率对比、耗时与成本（如apoferritin API成本$40.34），以及20S proteasome、TRPV2、huntingtin–HAP40、KSR–MEK四个详细轨迹剖析，展示智能体模仿专家工作流、自写代码与自训练CNN的具体方式，及垃圾类保留、错误模型比较等典型判断失误。

**证据与限制：**结果基于报告选定的100个基准任务与专家 deposited 参照，主要为2–4 Å分辨率范围的重建任务；未测试构象异质性大的样本；评测为计算评分对比，非湿实验或临床验证；报告为厂商与合作方自报，性能数据仅反映基准任务内的表现，不保证对其他数据集的适用性。

[原文](https://cdn.openai.com/pdf/cryoanalysisbench.pdf)
