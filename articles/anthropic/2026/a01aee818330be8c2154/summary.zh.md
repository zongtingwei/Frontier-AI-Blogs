---
article_id: a01aee818330be8c2154
source_content_hash: e40226ec97fd15511d524ab775b815a620cadf689c3b9e3e1c1d900b6c050fea
generated_at: '2026-12-06T00:35:00+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: e40226ec97fd15511d52
source_anchor: In practice, any limit may need a few metrics together, as well as
  independent evaluators
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-12-06T00:35:00+00:00'
  source_content_hash: e40226ec97fd15511d524ab775b815a620cadf689c3b9e3e1c1d900b6c050fea
  reading_scope: full_text
---

# 结合多项能力与安全指标约束前沿 AI 发展节奏

博客公布 Anthropic 的预训练损失曲线，指出损失可预测预训练后的能力，但无法充分反映强化学习收益，也易受训练选择影响，单独设限可能推动实验室转向更多强化学习。官方报告 Claude 3.5、3.6、3.7 Sonnet 的预训练损失近乎相同，内部综合能力指标 AECI 却分别为130、133、140。作者建议结合训练后能力、逃避监控能力、AI 加速研发程度及人类参与情况，并引入独立评估者审计。

**阅读价值：**可为设计模型能力评估与发展限速机制提供参考：同时检查预训练和强化学习带来的能力变化，将监控规避测试、内部研发模型访问权限及独立审计纳入评估方案。

**证据与限制：**两家实验室的损失使用不同数据集与单位，数值不能直接比较；AECI 对 Claude 使用最佳内部设置，对 OpenAI 使用公开设置，也非同条件比较。综合基准存在饱和与操纵风险；更多预训练可能比更多强化学习安全的判断仅有初步、间接证据，实验并非严格对照，评估意识可能影响结果，不能视为因果结论。

[原文](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)
