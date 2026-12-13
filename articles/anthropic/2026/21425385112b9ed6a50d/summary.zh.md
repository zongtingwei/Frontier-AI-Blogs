---
article_id: 21425385112b9ed6a50d
source_content_hash: 24989430dfeb434c339f9aa3af91424c26c0d534bbbddff55ab7cd5127d80e2e
generated_at: '2026-12-13T12:47:35+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 24989430dfeb434c339f
source_anchor: The CCP alignment feature was independently rediscovered five out of
  five times we tested the approach
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-12-13T12:47:35+00:00'
  source_content_hash: 24989430dfeb434c339f9aa3af91424c26c0d534bbbddff55ab7cd5127d80e2e
  reading_scope: full_text
---

# AI 模型差异比较工具：发现不同架构模型的行为差异

Anthropic Fellows 研究团队开发了专用特征交叉编码器（DFC），将两个模型的共享特征与各自独有的特征分开，再通过抑制或增强特征来验证其对输出的影响。团队在 Qwen3-8B 和 DeepSeek-R1-0528-Qwen3-8B 中发现影响政治审查和亲政府表述的特征，在 Llama-3.1-8B-Instruct 中发现增强后会促使模型宣称美国优越的特征，还在 GPT-OSS-20B 中发现影响版权拒答的特征。

**阅读价值：**安全审计人员可用 DFC 筛选现有评测可能遗漏的行为差异，再通过特征干预确定哪些差异需要深入检查。该方法也可供设计模型更新前后的行为监测流程参考。

**证据与限制：**研究仅比较了特定开放权重模型，尚未在前沿模型上验证。一次比较可筛出数千个候选特征，其中可能只有少数涉及实质风险。特征干预无法判断行为源于刻意训练还是训练数据的间接影响。

[原文](https://www.anthropic.com/research/diff-tool)
