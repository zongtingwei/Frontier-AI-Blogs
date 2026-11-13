---
article_id: d4182f5e5cc133842077
source_content_hash: 7d9cdb5d5c1e7691bd3fc47ff739bf874b96a8483cd6338fca19438b43de905f
generated_at: '2026-11-13T15:07:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7d9cdb5d5c1e7691bd3f
source_anchor: We conduct the largest pretraining poisoning experiments to date, pretraining
  models from 600M to 13B parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:26+00:00'
  source_content_hash: 7d9cdb5d5c1e7691bd3fc47ff739bf874b96a8483cd6338fca19438b43de905f
---

# LLM投毒攻击所需样本数接近恒定的技术报告

报告研究了LLM预训练与微调阶段的后门数据投毒攻击是否依赖投毒比例。团队从零预训练600M至13B参数的稠密自回归Transformer，在Chinchilla-optimal数据量（6B至260B token）上复现denial-of-service后门（触发词导致输出乱码），共训练72个模型。结果显示250份投毒文档即可在所有规模上成功植入后门（困惑度增幅超过阈值50），即使最大模型多训练20倍干净数据；100份样本则未成功。在Pythia-6.9B上以英语转德语的语言切换后门做消融，发现投毒批次密度和频率影响很小，绝对样本数主导攻击成功率；持续干净预训练会缓慢降低成功率。微调实验在Llama-3.1-8B-Instruct与GPT-3.5-turbo上复现类似结论：干净数据量增加两个数量级（1000到100000样本）对所需投毒数影响甚微，攻击保持近触发精度和基准能力。附加实验显示模拟对齐SFT可将后门成功率降至接近零，但报告未证明攻击能在真实后训练流程中存活。

**阅读价值：**可用于重新评估数据投毒威胁模型：安全评估和防御设计应以绝对投毒样本数而非比例为核心指标；报告给出的困惑度阈值、ASR/NTA/CA评测指标和语言切换基准可作为后门攻击研究的可复现评测方法；消融结果（数据密度、顺序、学习率、干净训练的影响）为防御策略如数据过滤和后训练清洗提供参考。

**证据与限制：**结论限于报告研究的两类后门（DoS和语言切换）及有触发词的显式触发设置，未测试更复杂行为或agentic后门；未演示端到端攻击穿透真实安全后训练，后门在干净训练下的持续性仅基于少量数据点；缩放趋势由符号回归拟合，函数形式对搜索空间约束敏感；部分消融在小规模或续训近似设置下进行，语言切换后门在预训练阶段属于分布外代理行为，与真实有害后门存在差异。

[原文](https://arxiv.org/pdf/2510.07192)
