---
article_id: af5e2061c747318e8d42
source_content_hash: 5df3b37b57e446f95d5a0c879f67d70ee1418abfa5a30d082a47b98d46fb7ded
generated_at: '2026-11-13T14:56:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5df3b37b57e446f95d5a
source_anchor: GPT-Rosalind-5.5 is incrementally trained from GPT-5.5 with training
  data related to beneficial
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:56:53+00:00'
  source_content_hash: 5df3b37b57e446f95d5a0c879f67d70ee1418abfa5a30d082a47b98d46fb7ded
---

# GPT-Rosalind-5.5 System Card：面向生命科学研究的受限部署推理模型报告

报告介绍GPT-Rosalind-5.5，一个从GPT-5.5增量训练的前沿推理模型，面向生物学、药物发现和转化医学研究，以研究预览形式仅向通过信任审查的科研机构、合格科学家和政府伙伴开放。模型被训练为不拒绝复杂的生物学查询，并以信任访问结构作为主要安全保障。在有益能力评测上：药物化学多模态评测pass@1为27.5%（GPT-5.5为25.1%），Genebench基因组学代理评测21.6%（20.4%），LifeSciBench外部专家评审基准63.4%（58.8%），专有且未污染的Labwork Bench湿实验排错评测63.2%（55.8%），且多数场景消耗更少token。Preparedness评测显示生物与化学领域达到High能力但低于Critical阈值，网络安全能力不高于GPT-5.5。安全保障包括信任访问审核、模型层面的生物与网络边界、监控审查与撤销机制及合同性安全要求；该部署不使用实时自动拦截监控器。

**阅读价值：**可用于了解生命科学专用前沿模型的能力边界与评测设计：包括多模态药物化学评测、长程基因组学代理任务、专家撰写湿实验协议排错数据集（52个协议各3题）、与Gryphon Scientific共建的未公开生物风险知识集（cons@32为81.1%），以及以50%正确率作为生物风险关注阈值的论证方法，对设计AI生物能力评测和安全框架有具体参考价值。

**证据与限制：**所有能力数值为OpenAI自报的基准评测结果，非湿实验验证或临床结果；模型仅面向受信任组织的受限研究预览，报告未公开评测数据与提示细节（Labwork Bench和蛋白质结合数据集为专有）。DNA序列设计任务上模型显著低于Ledidi基线（pass@1为13.64%），病毒学多选题低于GPT-5.5；2026年8月19日报告更正了GPT-5.5在硬负例蛋白质结合预测上pass@4从0.4%至1.48%的数值，提示早期报告存在勘误风险。

[原文](https://deploymentsafety.openai.com/gpt-rosalind-5-5/gpt-rosalind-5-5.pdf)
