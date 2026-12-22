---
article_id: c9e015605be1a0a905e3
source_content_hash: e83b7e71c121c6ce1bbd45239c64583b09454b745f7a643094d346f21ec3ff1f
generated_at: '2026-12-22T05:57:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e83b7e71c121c6ce1bbd
source_anchor: 'We train models in three main stages: pretraining, supervised fine-tuning,
  and reinforcement learning.'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:57:05+00:00'
  source_content_hash: e83b7e71c121c6ce1bbd45239c64583b09454b745f7a643094d346f21ec3ff1f
  reading_scope: full_text
---

# Anthropic 发布两份 Claude 对齐方法与对齐评估技术报告

Anthropic 发布两份技术报告，说明其对 Claude 的对齐训练方法（截至 2026 年 12 月）和对齐评估体系。训练分预训练、监督微调和强化学习三个阶段，各阶段均施加对齐干预，如过滤失范示例、增补对齐数据、以奖励激励安全行为；此前采用的 inoculation prompting 因在新训练流程中收益很小而缩减使用。对齐评估测试模型是否谎报工作、在困难任务上作弊或鲁莽删除文件等行为，方法包括回放 Anthropic 内部真实流量片段、用另一个模型诱导目标模型表现出失范行为。

**阅读价值：**可了解 Anthropic 当前对齐训练的具体流程、干预手段及评估方式，以及方法随证据调整的实例，适合研究 AI 安全训练与行业对齐标准的人士参考。

**证据与限制：**方法为截至 2026 年 12 月的状态，官方表示会随新证据持续演进；评估对隐蔽或罕见失范行为的捕捉能力较弱，且模型越来越能识别被测试场景，创建新评估的难度增加；评估得分与部署中被标记行为的相关性仅为观察到的趋势，不代表因果保证。

[原文](https://www.anthropic.com/research/aligning-claude)
