---
article_id: ce84536d93238d10df41
source_content_hash: 7cacab14ae7fa023f89dd9d3d1fc2befbe479d5ebce0a308312d456c068ee1a2
generated_at: '2026-12-16T04:06:33+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7cacab14ae7fa023f89d
source_anchor: an end-to-end SI model that delivers high-fidelity, ultra-low-latency
  speech-to-
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:06:33+00:00'
  source_content_hash: 7cacab14ae7fa023f89dd9d3d1fc2befbe479d5ebce0a308312d456c068ee1a2
  reading_scope: full_text
---

# Seed LiveInterpret 2.0：端到端同声传译语音到语音翻译与声音克隆技术报告

报告介绍字节跳动 Seed 的端到端同声传译模型 Seed LiveInterpret 2.0，将语音到语音同传翻译与跨语言声音克隆整合在统一框架中。方法上，基于 Seed LLM 系列预训练并接入音频编码器形成多模态模型，经约1000亿token的多任务多模态持续训练，再用人工标注数据做监督微调（学习读写策略、多说话人区分、翻译与克隆能力），最后提出两阶段强化学习框架：先用五维单轮奖励（检测准确性、翻译主动性、翻译质量、时长合规、格式一致性）热身，再引入含滞后惩罚与序列级质量的多轮奖励，并用自适应KL惩罚和PPO稳定训练。在RealSI长音频基准上，中译英语音到文本VIP达79.5，英译中70.1，均显著高于四个商业系统和SeamlessStreaming；语音到语音SVIP分别为67.8和64.7，且是对比中唯一支持声音克隆的系统。克隆语音平均延迟从近10秒降至约3秒。消融显示仅用时长奖励会导致模型缩短音频约35%并牺牲BLEURT，加入质量奖励可缓解；两阶段训练在质量与延迟上均优于单一奖励方案。

**阅读价值：**可用于了解语音到语音同传系统的架构设计（多模态LLM+流式音频输入+自回归语音合成）、同传任务的可验证奖励设计与PPO稳定训练技巧（自适应KL、两阶段奖励），以及VIP/SVIP、AL、FLAL等评测指标的用法；报告提供的奖励攻击消融对RL训练同类系统有直接参考价值。

**证据与限制：**评测限于中英双向，主要基于RealSI及部分内部数据集；商业基线匿名且部分系统采用重写策略，与人工译员不完全可比；翻译质量以人工评测为主，BLEURT/COMET仅作参考；多数商业系统不支持语音到语音任务，缺少直接对等比较；声音克隆涉及说话人身份，报告未讨论语音授权与隐私问题；模型于报告日期（2025年9月）描述，不保证后续产品状态。

[原文](https://arxiv.org/pdf/2507.17527)
