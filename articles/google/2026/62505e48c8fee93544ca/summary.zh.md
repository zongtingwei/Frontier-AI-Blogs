---
article_id: 62505e48c8fee93544ca
source_content_hash: a357e5b6608e67014a6b102f84ba3443acc76059301a622ff6419c540504ffa0
generated_at: '2026-12-02T01:47:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a357e5b6608e67014a6b
source_anchor: CellGemma recovers 48.9% of achievable signal averaged across all 32
  settings
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:47:48+00:00'
  source_content_hash: a357e5b6608e67014a6b102f84ba3443acc76059301a622ff6419c540504ffa0
  reading_scope: full_text
---

# CellGemma：用残差扰动建模预测跨小分子、基因、细胞因子与临床扰动的转录响应

报告介绍CellGemma，一个基于Gemma 4 E4B（4.5B有效参数）的自回归语言模型，用于预测细胞对小分子、基因（CRISPR）、细胞因子及临床肿瘤微环境扰动的转录响应。模型输入基线细胞序列（top 1,000表达基因）和扰动描述（SMILES或STRING互作组文本），生成相对于群体均值先验的带符号残差差异表达序列；词表扩展19,881个专用基因token，配合带非负指数约束和非对称损失的表达重建解码器。训练覆盖约5.64亿单细胞档案（5,000亿token），在10个扰动数据集（15,905种扰动、235个细胞系、20个组织谱系）上微调。在7种泛化机制、32个held-out评测设置中，CellGemma在Pearson Δ上恢复48.9%可达信号，超过均值平移基线（32.7%）和最强已发表模型TxPert（30.8%），是唯一在全部32个设置均超过均值基线的宽覆盖方法；匹配设置下对全部已发表基线实现1.00胜率（146次比较）。数据缩放实验显示扰动和细胞背景的多样性比单条件观测深度更重要。前瞻验证中，模型在GPNMB低/阴性甲状腺癌细胞系上完成19,880个基因敲低和15,000化合物虚拟筛选，经靶点-药物一致性排序并湿实验验证：NVP-BHG712在三条细胞系诱导浓度依赖的表面GPNMB上调，并增强GPNMB CAR T细胞对B-CPAP和IHH-4的杀伤；marimastat和DMH-1的选择性效应仅见于B-CPAP。

**阅读价值：**为细胞扰动响应预测提供统一架构和评测基准设计（7种泛化机制、跨数据集泄漏防护、Normalized Recovery与Benchmark Score双聚合指标）；残差建模、基因原生token化和STRING知识图谱条件化等组件及消融结果可供构建扰动模型参考；虚拟筛选-湿实验验证流程展示了AI优先级排序用于CAR T抗原调控假设生成的路径；数据缩放结论提示扰动数据集建设应优先扩展条件覆盖而非单条件深度。

**证据与限制：**群体先验依赖训练覆盖度，未见过扰动和背景的预测信息量有限；截断残差表示在无阈值全基因组排序指标（如ROC-AUC）上存在劣势。训练数据集中于癌细胞系和免疫细胞，更广泛组织和疾病的泛化未充分表征。前瞻实验限于已建立细胞系，未验证更复杂肿瘤和免疫微环境；效应的选择性及对健康组织的影响、治疗窗口均为未解问题；虚拟筛选中两屏共享模型假设可能产生一致错误。湿实验每条件仅约2个重复，两健康供体CAR T；报告为研究阶段概念验证，不构成临床建议。

[原文](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf)
