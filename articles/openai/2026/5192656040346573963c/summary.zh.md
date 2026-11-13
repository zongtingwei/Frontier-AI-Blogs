---
article_id: 5192656040346573963c
source_content_hash: 6a5c6275c2fcd7001396d7b4897f99833ad08446a5da2b1b71d9b58e55c25b66
generated_at: '2026-11-13T14:56:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6a5c6275c2fcd7001396
source_anchor: GPT-Rosalind-6 is a frontier reasoning model for biology, drug discovery,
  and translational
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:56:52+00:00'
  source_content_hash: 6a5c6275c2fcd7001396d7b4897f99833ad08446a5da2b1b71d9b58e55c25b66
---

# GPT-Rosalind-6 System Card Addendum：生命科学前沿推理模型的生物能力评估与部署防护报告

报告介绍 GPT-Rosalind-6，一个面向生物学、药物发现和转化医学的前沿推理模型，与 GPT-6 Astra 使用相同权重，未新增训练数据或额外后训练，仅通过可信访问方式向经审核的科研机构、企业和政府部门开放，对双用途生物问题拒绝更少。在有益能力评测上，最高推理预算下该模型在 MedChemBench v7 得 49.6%（上一代 28.9%）、GeneBench Pro v13 单次成功率 37.7%（16.7%）、LifeSciBench Gold 得 61.3%（44.0%）。Preparedness 评测中，生物与化学领域定为 High（低于 Critical），四项 High 能力评测中拒答调整后有三项超过指示性阈值（如 TroubleshootingBench pass@1 59.0%），四项 Critical 能力评测（AAV 衣壳包装预测 Spearman 0.529、SHP2 功能预测 R² 0.38、冠状病毒-ACE2 细胞进入筛查 0.42、噬菌体-质粒共进化 NLL 13.41）均未达阈值；网络安全沿用母模型评估定为 Critical，AI 自我改进低于 High。防护包括可信访问审查、模型层生物与网络边界、监控与执行机制，生物安全 Severe 基准通过率 98.1%，历史越狱攻击下任务成功率 14.3%。

**阅读价值：**可用于了解该可信访问生命科学模型的评测方法与结果，包括三项有益能力基准和八项生物风险 Preparedness 评测的具体分数、阈值设定与上一代及母模型对比，以及可信访问、企业安全控制、监控执行等部署防护结构，为评估前沿生物模型的开放与风控方式提供参考。

**证据与限制：**所有分数基于报告设定的特定基准版本与推理预算，GeneBench 评测使用与生产不同的配置；Critical 阈值为专家判断的初步估计，可能随评测完善而变化；评测只提供特定能力证据而非完整生物危害能力测试；安全基准随版本更新，结果不能直接与历史系统卡比较；网络安全与 AI 自我改进结论沿用 GPT-6 Astra 评估，本报告未重测；部分安全对比因评测版本和推理设置不同仅为描述性比较。

[原文](https://deploymentsafety.openai.com/gpt-rosalind-6/gpt-rosalind-6.pdf)
