---
article_id: bc1a61aec959b957d136
source_content_hash: 186b0b5fc28ebc7ab68ec131932d67ae9fe0f6ec9739ec7f8a1d56f7b344794c
generated_at: '2026-12-19T06:33:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 186b0b5fc28ebc7ab68e
source_anchor: We trained this model using Reinforcement Learning from Human Feedback
  (RLHF), using the same methods
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:15+00:00'
  source_content_hash: 186b0b5fc28ebc7ab68ec131932d67ae9fe0f6ec9739ec7f8a1d56f7b344794c
  reading_scope: full_text
---

# ChatGPT 发布介绍：基于 RLHF 的对话模型

博客介绍 ChatGPT，一个以对话形式交互的模型，是 InstructGPT 的姊妹模型，可回答追问、承认错误、质疑错误前提并拒绝不当请求。训练方法为 RLHF：先由人类训练员撰写双方对话做监督微调，再收集模型回复的质量排序数据训练奖励模型，用 Proximal Policy Optimization 迭代微调；模型基于 GPT-3.5 系列，2022 年初完成训练。官方列出局限包括可能生成看似合理但错误的答案、对输入措辞敏感、回答冗长、面对模糊提问常直接猜测而非澄清，且有时响应有害指令或表现偏见，并借助 Moderation API 警告或拦截不安全内容。

**阅读价值：**可用于了解 ChatGPT 发布时的定位、训练流程三步法（监督微调、奖励模型、PPO）以及官方当时自述的局限性清单。

**证据与限制：**属于 2022 年研究预览阶段的官方介绍，模型此后已有大幅演进；局限描述为官方自报，未提供量化评测数据。

[原文](https://openai.com/index/chatgpt)
