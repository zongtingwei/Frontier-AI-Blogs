---
article_id: 87477ad8b4769c320a36
source_content_hash: 00de1fa303d849cfc4aeb827f7b99c3ca4ac16396d4eeac3feefca6bd77d5671
generated_at: '2026-12-18T01:57:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 00de1fa303d849cfc4ae
source_anchor: trained language models that are much better at following user intentions
  than GPT‑3 while also making them more truthful
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:03+00:00'
  source_content_hash: 00de1fa303d849cfc4aeb827f7b99c3ca4ac16396d4eeac3feefca6bd77d5671
  reading_scope: full_text
---

# InstructGPT：用 RLHF 让语言模型遵循指令

OpenAI 介绍 InstructGPT 模型：基于 API 用户提交的 prompt，标注员先写示范数据做监督微调，再对模型输出排序训练奖励模型，最后用 PPO 算法以奖励模型为奖励信号微调 GPT-3。结果显示标注员更偏好 1.3B InstructGPT 而非 175B GPT-3 的输出，模型编造事实更少、毒性输出略降，且在学术 NLP 评测上通过混入预训练数据避免了性能下降。这些模型当时已作为 API 默认语言模型部署。

**阅读价值：**了解 RLHF 微调语言模型的具体三步流程（示范采集、奖励模型训练、PPO 微调），以及缓解对齐税的方法（混入原始预训练数据做似然训练），可用于研究人类反馈对齐技术。

**证据与限制：**博客自述模型仍会生成毒性、偏见、性暴力内容并编造事实；仅在英文指令上训练，偏向英语文化价值观；模型可能更易被滥用以生成不安全输出，可靠拒绝指令仍是开放问题。对更广泛用户群体偏好和人类意见分歧输入的表现需进一步研究，毒性相关部分指标（如色情暴力内容发生率）与 GPT-3 相比无显著改善。

[原文](https://openai.com/index/instruction-following)
