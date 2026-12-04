---
article_id: 62505e48c8fee93544ca
source_content_hash: cca950071dea36e32d02d64a650c7e59103e6beff32cee92180b1b9be54589e2
generated_at: '2026-12-04T02:34:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cca950071dea36e32d02
source_anchor: recovers 49% of the achievable biological signal on differential expression
  correlation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T02:34:05+00:00'
  source_content_hash: cca950071dea36e32d02d64a650c7e59103e6beff32cee92180b1b9be54589e2
  reading_scope: full_text
---

# CellGemma技术报告：用自回归语言模型预测细胞对多样扰动的转录响应

报告介绍CellGemma，一个基于Gemma 4 E4B（4.5B有效参数）的自回归语言模型，用于预测小分子、基因、细胞因子及临床扰动下的转录响应。模型以约5.64亿单细胞谱（5000亿token）训练，在10个扰动数据集（15,905个扰动、235个细胞系、20种组织谱系）上微调，采用残差扰动建模：给定基线细胞句子和扰动描述（SMILES或STRING互作组序列），生成相对于群体平均响应的有符号残差差异表达基因序列，并配合19,881个专用基因token与非负指数约束的表达重建解码器。在32个留出评测设置、7种泛化机制下，其Pearson Δ归一化恢复率为49%，均值偏移基线为33%，最佳已发表宽覆盖模型TxPert为31%，CellGemma是唯一覆盖全部设置并在每个设置上超过均值基线的方法（146次两两对比胜率1.00）。数据缩放实验显示扰动和细胞背景的多样性比每个条件的观测深度更关键。前瞻验证中，模型在GPNMB低表达或不表达的甲状腺癌细胞系（B-CPAP、IHH-4、TPC-1）上模拟全基因组敲低（19,880个基因）和15,000化合物虚拟筛选，经湿实验确认NVP-BHG712在全部三系浓度依赖地提高表面GPNMB并增强GPNMB CAR T细胞杀伤（B-CPAP和IHH-4），marimastat与DMH-1仅在B-CPAP有效；tesaglitazar和TGX-221无可见效果。

**阅读价值：**了解残差建模、基因原生token化和知识图谱条件化等设计如何使基础模型超越群体均值基线；其数据多样性优于数据深度的缩放结论可为构建扰动预测数据集提供参考；虚拟筛选-湿实验验证流程展示了用模型生成可检验癌症生物学假设的工作范式。

**证据与限制：**各基准的信噪上限不同，不同基线架构覆盖11至32个设置不等，跨方法比较依赖共享子集；训练数据集中于癌细胞系和免疫细胞，更广组织与疾病泛化未充分表征；前瞻实验仅在已建立的甲状腺癌细胞系进行，对健康组织的选择性、更复杂肿瘤微环境中的活性及剂量安全窗均未确定；CAR T杀伤增强的效果随细胞系和化合物而异，TPC-1虽表面GPNMB升高仍耐受；报告自述该模型为研究阶段工具，用于生成可实验检验的假设而非临床建议。

[原文](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf)
