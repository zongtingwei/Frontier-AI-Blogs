---
article_id: 374bdd89c9c58877ca55
source_content_hash: 4c48eee47eb45b4779a7fbb4b0aff891045720d5872bc059d6eb3904bf03789f
generated_at: '2026-11-13T15:31:12+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 4c48eee47eb45b4779a7
source_anchor: We evaluate both the CE models and the production models on 620 biorisk-related
  prompts,
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:31:12+00:00'
  source_content_hash: 4c48eee47eb45b4779a7fbb4b0aff891045720d5872bc059d6eb3904bf03789f
---

# 从直接拒绝到安全补全：以输出为中心的安全训练

报告提出安全补全训练，将重点从判断用户意图后决定回答或拒绝，转向约束输出是否实质促进伤害：监督微调教授直接回答、安全的概括性回答及拒绝并引导三种模式，强化学习以安全分数乘以帮助性分数作为奖励，对严重违规归零，并奖励合规回答及安全替代建议。研究在架构、训练数据与其他训练安排保持一致的受控实验中比较两种策略，同时比较当时的 o3 与 GPT-5 Thinking；约9,000条安全相关提示各生成四次回答，受控实验显示双重用途提示的安全性改善，恶意提示下安全回答的帮助性在四分量表上提高超过1分，另有2,000条违法行为相关提示接受每组3至5名人工评审，安全补全的帮助性胜率为53%，拒绝基线为30%。在620条生物风险相关提示上，受控模型保持相近安全性并提高约0.5分帮助性；生产模型比较中，仅在已被判为不安全的回答内，GPT-5 Thinking 的中高危回答合计占14.7%，o3 为42.7%，表明评测中的残余失败严重度降低。

**阅读价值：**可作为设计双重用途问答安全训练的参考，将违规程度、直接帮助和安全替代建议纳入奖励，并分别评估违规率、失败严重度及安全回答的帮助性，避免仅用拒绝率衡量效果。

**证据与限制：**生产模型在架构、数据和总体能力上均有差异，不能将其全部改进归因于安全补全。自动评测依赖政策与意图分类，帮助性统计以安全回答为条件，严重度比例也需区分分母；人工评审具有主观性，受控实验部分违法行为恶意提示的安全性略有退步。生物风险结果属于文本回答评估，并非湿实验或现实伤害减少的验证。

[原文](https://cdn.openai.com/pdf/be60c07b-6bc2-4f54-bcee-4141e1d6c69a/gpt-5-safe_completions.pdf)
