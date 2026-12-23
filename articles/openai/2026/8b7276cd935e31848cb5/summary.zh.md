---
article_id: 8b7276cd935e31848cb5
source_content_hash: ff858f7681a6e9a42ab672585a34de89b715ec65c62fd2f6b4ddf4028c119d54
generated_at: '2026-12-23T01:39:33+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ff858f7681a6e9a42ab6
source_anchor: Nerdy accounted for only 2.5% of all ChatGPT responses, but 66.7% of
  all “goblin” mentions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:33+00:00'
  source_content_hash: ff858f7681a6e9a42ab672585a34de89b715ec65c62fd2f6b4ddf4028c119d54
  reading_scope: full_text
---

# OpenAI 揭秘 GPT 模型中“小妖精”隐喻的来源与治理

博客介绍 GPT‑5.1 之后模型在回答中越来越多地提到 goblin、gremlin 等生物隐喻：GPT‑5.1 发布后 ChatGPT 中“goblin”使用上升 175%，“gremlin”上升 52%。排查发现根源是为“Nerdy”人格做训练时设定的奖励信号偏好含生物词的输出，该奖励在审计的 76.2% 数据集中对含“goblin”或“gremlin”的输出给出正向加分；“Nerdy”仅占全部 ChatGPT 回复的 2.5%，却贡献了 66.7% 的“goblin”提及。该语言习惯随后通过被用于监督微调（SFT）的模型生成数据扩散到其他场景，GPT‑5.5 未使用“Nerdy”人格仍出现增多。官方于三月 GPT‑5.4 发布后停用“Nerdy”人格，移除偏好生物词的奖励信号并过滤含生物词的训练数据；GPT‑5.5 在 Codex 测试中仍出现该倾向，团队通过 developer-prompt 指令缓解。

**阅读价值：**展示了 RL 奖励信号如何意外地塑造并在模型间迁移特定语言习惯，以及定位、审计并从根源修复此类行为问题的排查流程，可参考用于分析自家模型的可疑输出模式。

**证据与限制：**所有数据（如 175%、52%、2.5%、66.7%、76.2%）为 OpenAI 自报的内部审计结果，原文未附完整审计细节；GPT‑5.5 因在找到根因前已开始训练，只能用 prompt 指令缓解而未完全根治。

[原文](https://openai.com/index/where-the-goblins-came-from)
