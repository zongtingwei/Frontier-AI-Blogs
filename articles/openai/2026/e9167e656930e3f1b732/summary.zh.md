---
article_id: e9167e656930e3f1b732
source_content_hash: 7c7724cc1313d9edfb8e544612ac0f13987102c956cc8e753b77064b43834071
generated_at: '2026-11-13T06:49:37+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 31392af219e3ef
source_anchor: Our datapoint analysis pipeline flagged 200 (27.4%) broken tasks
validation: schema, Chinese text, exact source anchor, source version
---

# 区分编程评测中的能力信号与数据噪声

OpenAI 审计 SWE-Bench Pro 的731道公开任务，自动筛选出286道疑似问题任务，再开展智能体辅助调查和每题五名工程师的复核。两条审查路径分别认定200道和249道任务存在破坏评测有效性的问题，涉及测试过严、要求缺失、覆盖不足及提示误导。官方据此估计约30%的任务有问题，并撤回此前推荐采用该基准的建议，主张加强面向模型能力的专门题目设计与质量检查。

**阅读价值：**为编程基准审计提供具体流程与问题分类，帮助区分模型真实失败、测试误判，以及不完整实现通过测试的情况。

**证据与限制：**深入复核集中于自动筛出的子集，可能遗漏其他问题；人工与智能体判断也存在分歧。约30%是此次审计估计，不宜直接用来校正所有模型分数。

[原文](https://openai.com/index/separating-signal-from-noise-coding-evaluations)
