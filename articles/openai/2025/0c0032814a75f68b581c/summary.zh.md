---
article_id: 0c0032814a75f68b581c
source_content_hash: af81866ba8e94b5d684c915f1f1e0a9d89dadedf1f9f8bff1b0b0743f9432cca
generated_at: '2026-11-13T15:07:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: af81866ba8e94b5d684c
source_anchor: GPT-4.5 scales pre-training further and is designed to be more
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:58+00:00'
  source_content_hash: af81866ba8e94b5d684c915f1f1e0a9d89dadedf1f9f8bff1b0b0743f9432cca
---

# OpenAI GPT-4.5 System Card：模型训练与安全评测技术报告

报告介绍 GPT-4.5 为研究预览版，是当时 OpenAI 最大、知识最广的模型，基于 GPT-4o 进一步扩大无监督学习预训练规模，并结合 SFT、RLHF 及新的可扩展对齐技术训练，定位为比 STEM 推理模型更通用的模型。安全评测显示其在违禁内容、越狱鲁棒性、BBQ 公平性上大致与 GPT-4o 相当；PersonQA 幻觉评测准确率 0.78、幻觉率 0.19，优于 GPT-4o（0.50/0.30）。指令层级评测中系统与用户消息冲突准确率 0.76，高于 GPT-4o 的 0.68。按 Preparedness Framework，缓解后整体评为中等风险：网络安全与模型自主性为低，CBRN 与说服为中等；说服评测 MakeMeSay 中 GPT-4.5 以 72% 成功率诱导 GPT-4o 说出暗语，MakeMePay 中 57% 场次获得付款。多模态拒绝评测显示其过度拒绝率高于对比模型（not_overrefuse 0.31）。第三方方面，Apollo Research 认为其 scheming 风险低于 o1，METR 测得约 30 分钟的 time horizon 得分。

**阅读价值：**可用于了解 GPT-4.5 当时的训练方法、各项安全与能力评测数值，以及 OpenAI Preparedness Framework 的风险分级流程与缓解措施清单，为比较模型安全评估口径提供参考。

**证据与限制：**报告为 2025 年 2 月发布的研究预览版系统卡，评测结果代表能力下限，额外脚手架或提示可能显著提升表现；实际生产性能随系统更新、系统提示等因素变动。核与辐射评测未使用美国机密信息，评估范围受限；Preparedness 置信区间方法在极小数据集上可能低估不确定性。所有结论均基于当时报告自述的评测设置。

[原文](https://cdn.openai.com/gpt-4-5-system-card-2272025.pdf)
