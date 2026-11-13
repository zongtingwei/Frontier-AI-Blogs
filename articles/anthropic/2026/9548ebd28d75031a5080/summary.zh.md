---
article_id: 9548ebd28d75031a5080
source_content_hash: af0a5e3bf8c3464ba9dda633cd160f930ec9e57ed5070b3a568dd00ace087fa2
generated_at: '2026-11-13T15:07:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: af0a5e3bf8c3464ba9dd
source_anchor: We release all code, models, and datasets, including investigation
  runs on five target models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:01+00:00'
  source_content_hash: af0a5e3bf8c3464ba9dda633cd160f930ec9e57ed5070b3a568dd00ace087fa2
---

# CHIVE：用反事实实验评估 LLM 行为解释的技术报告

报告介绍 CHIVE（Counterfactual Hypothesis Investigation Via Edits），一个代理式流水线：在 WildChat 等真实对话提示上采样目标模型响应，筛选意外行为，用 5–15 次反事实提示编辑调查成因，并由独立裁判验证。评估数据要求行为至少发生 30%，真命题需编辑使行为率变化至少 50 个百分点、假命题至多 15 个百分点，经三项质量过滤后共产生数千条带验证标签的反事实主张（每条调查约 $1.9 API 成本）。主要结果有二：其一，激活 oracle、自然语言自编码器（NLA）和稀疏自编码器（SAE）三类可解释性工具在 Gemma-3-27B-IT 与 Qwen3-8B 两个目标模型上均未给预测代理带来超过仅读转录基线的提升（AUROC 差异在 −0.012 至 +0.004 之间，置信区间均跨零），与此前在窄域微调审计游戏中有效形成对比；其二，用 CHIVE 数据训练模型预测自身行为的反事实结果，在留出调查、分布外 PETRI 提示源及提示设置上均显著优于未训练基线，训练开放解释则结果好坏参半。自训练与交叉训练模型表现相当，无特权内部信息访问的证据。

**阅读价值：**提供了可复用的反事实行为解释评估方法与大规模训练/评测数据集，可用于检验可解释性工具在自然行为上的实际增益，或训练模型预测提示编辑对自身行为的影响；附录中的成本分解（评估每调查约 $1.9）有助于估算复现预算。

**证据与限制：**评估仅限只读访问，不能用干预类方法；任何有采样权限者可直接运行反事实，评估只是真实使用场景的代理。仅测试了三类激活读取工具，权重或电路级方法未覆盖；无提升的结论不必然推广到无可检反事实的更难场景（如未言明的评测感知）。自然行为成因多为上下文特定特征而非异常激活内容，可能是阴性结果的一种解释。开放解释训练在部分模拟器上产生误导，自解释混合结果需谨慎引用。

[原文](https://arxiv.org/pdf/2608.16747)
