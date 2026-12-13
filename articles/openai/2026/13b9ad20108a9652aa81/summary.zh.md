---
article_id: 13b9ad20108a9652aa81
source_content_hash: 3e5954edcd7584353685ff520eb8f1fc5f34696a0d79ef28ae5b215664ed15de
generated_at: '2026-12-13T13:04:59+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3e5954edcd7584353685
source_anchor: "improves IH robustness by +10.0% on average across 16 in-\n      \
  \                                               distribution, out-of-distribution,\
  \ and human red-teaming benchmarks"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:04:59+00:00'
  source_content_hash: 3e5954edcd7584353685ff520eb8f1fc5f34696a0d79ef28ae5b215664ed15de
  reading_scope: full_text
---

# OpenAI 技术报告：IH-Challenge 强化学习训练数据集提升前沿 LLM 指令层级鲁棒性

OpenAI 报告介绍 IH-Challenge，一个用于强化学习训练的指令层级（Instruction Hierarchy, IH）数据集，旨在让模型在 system、developer、user、tool 等角色指令冲突时可靠遵循优先级，防御越狱、系统提示词提取和智能体提示注入。数据集按三条原则设计：任务保持 IF-simple（难度来自 IH 冲突而非难题）、每个任务可用 Python 代码客观打分以避免 LLM 评判器被 reward hacking、任务家族多样化以避免捷径学习（如过度拒答）。构建流程分两阶段：先离线用 LLM 生成任务骨架（含高优先级指令、低优先级占位符和 Python 评分器）并过滤验证，再训练中用无安全护栏的攻击者模型通过 propose–evaluate–revise 循环在线合成对抗性冲突提示，对防御者 GPT-5-Mini 做策略梯度训练。微调后的 GPT-5-Mini-R 在 16 个分布内、分布外及人类红队基准上 IH 鲁棒性平均提升 10.0%（84.1%→94.1%），在安全规范系统提示下不安全行为从 6.6% 降至 0.7% 且保持有用性，内部静态智能体提示注入评测达饱和（0.44→1.00），GPQA Diamond、AIME 2024 等能力几乎无回退（chat win-rate 对 o1 下降 0.05）。自适应人类红队攻击成功率从 36.2% 降至 11.7%，加 output monitor 进一步降至 7.1%。数据集已在 Hugging Face 开源。

**阅读价值：**可用于理解如何用程序化可验证奖励做 RL 训练指令层级；研究者可复用其开源任务骨架、Python 评分器和在线对抗合成流程；报告的消融（Anti-Overrefusal 子集对控制过度拒答的作用）、系统级缓解措施对比及自适应红队协议对安全训练设计有直接参考价值。

**证据与限制：**结果基于 GPT-5-Mini 这一模型和 OpenAI 内部评测（部分含 LLM 评判器），对其他模型或架构的适用性未验证；内部提示注入评测已饱和可能低估天花板；能力回退以自报基准衡量；对抗训练鲁棒性是当前快照，报告也指出自适应攻击仍可持续提升 ASR；结论属研究参考，不构成对实际部署效果的保证。

[原文](https://arxiv.org/pdf/2603.10521)
