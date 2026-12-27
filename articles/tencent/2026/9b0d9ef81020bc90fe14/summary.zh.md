---
article_id: 9b0d9ef81020bc90fe14
source_content_hash: 8ef1e1826a5b9ae88b0cda054e438ec3ce77ae8990a89df27d67f65411db34a7
generated_at: '2026-12-27T00:49:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8ef1e1826a5b9ae88b0c
source_anchor: On the RFD4-Proteina benchmark, we evaluated 33,600 designs at 200
  attempts per target condition
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-27T00:49:39+00:00'
  source_content_hash: 8ef1e1826a5b9ae88b0cda054e438ec3ce77ae8990a89df27d67f65411db34a7
  reading_scope: full_text
---

# HyDeNovo-1.0 技术报告：联合生成蛋白质序列与全原子结构的生物分子设计模型

报告介绍 HyDeNovo-1.0，一个通用生物分子设计模型，由 Bio-VA-VAE 分子分词器（每残基 32 维向量）与 213.8M 参数的流生成器组成，总计 471.0M 参数，联合生成蛋白质序列与全原子结构，支持从链长直接生成、围绕催化基序搭骨架以及设计与蛋白质、小分子和 DNA 的界面。评测采用 RFD4-Proteina 基准，每目标条件 200 次尝试、共 33,600 个设计，AlphaFold 3 评估下 168 个条件中 167 个至少有一个通过；蛋白质界面设计相对 RFD4-Proteina High 提升明显（骨架输入 32.0% 对 19.3%，全原子输入 29.2% 对 16.9%）。多模态偏好训练（MPT）使 DISCO 配体通过率上升 4.1 个百分点，但使 M-CSA 催化基序通过率下降 2.1 个百分点，并降低单体全α折叠占比。报告还测试了近期（2025 年 2 月后）目标的泛化、功能提示引导与结合位点预测，并说明结合、选择性与催化活性均需实验验证。

**阅读价值：**了解该模型的架构（残基-残基对双向更新、Flow-DPO 偏好训练）、基准评测协议与消融结论，可用于对比蛋白质/配体界面设计方法的通过率、簇多样性与计算成本指标；报告附基准数据与分析代码供复核。

**证据与限制：**结果全部为计算评估（AF3、Boltz-2 等预测器），结合、选择性与催化活性未做湿实验验证；部分评估预测器参与了偏好训练标签，独立性受限；DNA 仅有三个目标，样本不足以可靠排名方法；超长链评估依赖 Boltz-2 且样本量小。

[原文](https://raw.githubusercontent.com/Tencent-Hunyuan/Hyra-results/main/AI4Science/hydenovo/HyDeNovo_Technical_Report.pdf)
