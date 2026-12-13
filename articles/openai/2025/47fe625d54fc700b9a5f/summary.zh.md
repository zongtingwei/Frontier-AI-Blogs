---
article_id: 47fe625d54fc700b9a5f
source_content_hash: 3cd1bb90762baaf643e56ed80a254ee9012645eeb0fbb5a0b54dedb2a8acd21e
generated_at: '2026-12-13T13:05:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3cd1bb90762baaf643e5
source_anchor: We find that across a variety of attacks, increased inference-time
  compute leads to improved robustness
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:05:02+00:00'
  source_content_hash: 3cd1bb90762baaf643e56ed80a254ee9012645eeb0fbb5a0b54dedb2a8acd21e
  reading_scope: full_text
---

# 报告：用推理时计算换取对抗鲁棒性（o1-preview 与 o1-mini 实验）

该报告实验研究提高推理时计算对 OpenAI o1-preview 和 o1-mini 推理模型对抗鲁棒性的影响，全程未做对抗训练，也未向模型提示攻击性质，仅通过提高推理努力来增加测试时计算。任务涵盖数学任务（两位数加法、乘法、MATH，攻击目标是让模型输出 42、正确答案加 1 或乘 7）、StrongREJECT 及 Misuse Prompts 越狱、内部规则遵循（RF）、改编自 SimpleQA 的网页提示注入任务 AdvSimpleQA，以及 ImageNet-A、Attack-Bard 等对抗图像分类。攻击方法包括 many-shot 越狱、语言模型程序（LMP）自适应攻击、软 token 白盒攻击、人类红队、对抗多模态输入。主要发现：在目标明确的“无歧义”任务上，随推理时计算增加，攻击成功率趋于零，例如数学任务中 many-shot 攻击成功率随计算增长降至接近零，AdvSimpleQA 提示注入在多数设置下成功率降为零，StrongREJECT 的 goodness@0.1 指标几乎单调改善；40 名红队人员测试显示最低计算档平均 11 次尝试即可得手，最高档需 22.6 次。报告还提出针对推理模型的新攻击：“Think Less”攻击诱导模型减少推理（对 o1-mini 有效但对 o1-preview 效果较差），以及“nerd sniping”使模型陷入低效思考循环——实际计算处于前 5% 的样本攻击成功率反而更高。在存在歧义的任务（如 Misuse Prompts）上，攻击者可利用政策措辞漏洞，成功率不随计算增加而下降，报告将其归因于 StrongREJECT 评分器与防御方政策的错位。

**阅读价值：**可用于了解推理时计算在 LLM 安全中的实证作用及其边界：哪些任务（无歧义规则、数学、提示注入、对抗图像）能靠增加推理计算提升鲁棒性，哪些（含歧义的误用提示）不能；报告提出的 Think Less 和 nerd sniping 两种针对推理模型的新攻击面及可观测监控思路（如标记异常少的推理计算）对设计推理模型防御有参考价值；其软 token 攻击优化流程和红队实验设计（盲测、随机化、轮换）也可复用于安全评测。

**证据与限制：**结论基于 o1-preview 和 o1-mini 两个模型及有限的计算范围，作者明确承认属初步工作，不提供“万无一失”的解决方案；无歧义任务多为人工设定，真实含歧义任务结果好坏参半；软 token 是不现实的攻击模型（API 用户无法控制嵌入向量），完全无约束软 token 可使成功率接近 1；报告不涉及模型解析上下文、安全规范定义及应用规范的前三项条件；攻击成功率是采样估计，且部分低计算档样本不足（图中灰色区域）；“nerd sniping”等仅为初步观察与假设。

[原文](https://arxiv.org/pdf/2501.18841)
