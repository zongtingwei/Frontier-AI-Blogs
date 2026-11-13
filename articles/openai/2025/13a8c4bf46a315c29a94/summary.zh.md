---
article_id: 13a8c4bf46a315c29a94
source_content_hash: c0b2042dcd543d30c34cfe587158b3b39231e71fd45d683bc13c17082439c894
generated_at: '2026-11-13T07:30:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 89ffffc6a8186d
source_anchor: We created BrowseComp as a benchmark for browsing that is both challenging
  for models and easy to verify.
validation: schema, Chinese text, exact source anchor, source version
---

# BrowseComp：评测浏览智能体查找难寻信息的基准

文章介绍开源基准 BrowseComp，包含1,266道答案简短、易核验但检索困难的问题，用于评估智能体跨网站寻找线索、调整搜索策略和持续推理的能力。官方评测中，Deep Research准确率为51.5%，GPT‑4o启用浏览后为1.9%，增加推理计算和多次采样也能改善表现。其设计强调“难找、易验证”，刻意避开开放式长答案和歧义处理。

**阅读价值：**可用于设计浏览智能体的困难检索评测，比较搜索策略、计算预算及答案选择方法，并借鉴短答案与可核验证据结合的出题方式。

**证据与限制：**该基准不代表日常开放式查询，成绩能否泛化尚不明确；Deep Research接受过专门提升此类任务能力的训练，模型比较需考虑这一条件。

[原文](https://openai.com/index/browsecomp)
