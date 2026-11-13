---
article_id: 8c9814261eb64ba22842
source_content_hash: 161d8b4e724cdb6ad6227fe899e165d70e6628beeb6f2176376fde9b0d303a37
generated_at: '2026-11-13T06:58:52+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ce17abad8cc0cd
source_anchor: All of the datasets that appear in this section have extended thinking
  turned off.
validation: schema, Chinese text, exact source anchor, source version
---

# 教会 Claude 理解理由：对齐训练的详细实验

这篇详细研究报告比较伦理建议对话、宪法相关合成文档、正面 AI 故事及多样化强化学习环境对智能体失准的影响。“困难建议”数据的消融显示，依据宪法重写最终回答是关键步骤；文中所说的理由是面向用户的解释，并非内部思维链。实验还发现，合成文档训练与高质量对话训练的收益可在后续强化学习中保持，而直接针对评测训练未必改善更广泛的审计指标。

**阅读价值：**提供合成数据生成、重写、筛选和消融实验的具体思路，可供研究者设计分布外验证与训练数据质量检查。

**证据与限制：**实验主要针对 Sonnet 和 Haiku 级模型，缺少跨规模与跨实验室的系统证据；机制解释仍属假设，方法不能替代合理奖励设计，也不能排除未被评测发现的有害行为。

[原文](https://alignment.anthropic.com/2026/teaching-claude-why)
