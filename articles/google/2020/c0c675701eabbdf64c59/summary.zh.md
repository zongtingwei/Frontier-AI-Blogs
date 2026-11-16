---
article_id: c0c675701eabbdf64c59
source_content_hash: 0fc991734cf17840c5c0c14f34ea5f09da4d6d6d228803aa47aef682f50675bc
generated_at: '2026-11-16T11:05:33+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 0fc991734cf17840c5c0
source_anchor: these structure predictions have not been experimentally verified
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:33+00:00'
  source_content_hash: 0fc991734cf17840c5c0c14f34ea5f09da4d6d6d228803aa47aef682f50675bc
  reading_scope: full_text
---

# AlphaFold 对 COVID-19 相关蛋白结构的计算预测

DeepMind 于 2020 年疫情期间用 AlphaFold 系统发布 SARS-CoV-2 部分研究不足蛋白（膜蛋白、3a、Nsp2、Nsp4、Nsp6、木瓜样蛋白酶 C 端结构域）的结构预测，模型经与 PDB 中实验测定的刺突蛋白结构比对获得信心，并附每残基置信度分数。预测在未经同行评审的情况下以 CC-BY 许可开放，供研究者作为假设生成工具。2020 年 8 月更新指出，ORF3a 实验结构发布后，其次优预测模型与实验结果高度吻合，促使团队发布了五个未测定蛋白的最新（第三版）预测。

**阅读价值：**展示了计算结构预测在突发公共卫生事件中快速提供假设的速度优势，以及通过与实验结构比对检验预测质量的做法；对研究这些蛋白的结构生物学工作者有历史参考价值。

**证据与限制：**所有预测均未经实验验证，官方明确表示无法确定准确性，主要针对缺乏合适模板的蛋白；ORF3a 案例中主模型拓扑部分有误，仅次优模型吻合实验，说明预测可靠性有限。

[原文](https://deepmind.google/blog/computational-predictions-of-protein-structures-associated-with-covid-19)
