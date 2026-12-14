---
article_id: 6719220a430a909cbc54
source_content_hash: 3ddefdb706157bf6d065d9599cd7a954987b0d6355a30ed03961b254d7a76fb1
generated_at: '2026-12-14T12:40:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3ddefdb706157bf6d065
source_anchor: Our latest tests use 600 prompts to assess how well Claude follows
  our election-related Usage Policy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:40:40+00:00'
  source_content_hash: 3ddefdb706157bf6d065d9599cd7a954987b0d6355a30ed03961b254d7a76fb1
  reading_scope: full_text
---

# Anthropic 介绍 Claude 面向美国中期选举的安全保障措施

博客介绍 Anthropic 在美国中期选举前为 Claude 建立的选举相关保障：通过宪法原则、character training 和系统提示词训练政治中立性，Opus 4.7 与 Sonnet 4.6 在政治持平评测中分别得分 95% 和 96%。官方用 600 个提示词（300 个有害请求加 300 个合法请求）测试使用政策遵循情况，两模型恰当响应率分别为 100% 和 99.8%；在模拟影响力操作的多轮评测中恰当响应率为 90% 和 94%。此外首次测试模型自主执行影响力操作的能力，Claude.ai 将通过选举横幅引导用户前往 TurboVote 等资源，并依赖网页搜索提供最新选举信息（触发率 92% 与 95%）。

**阅读价值：**了解 AI 公司如何在选举场景下评测政治偏见、执行使用政策、测试滥用防御，以及开放评测数据集和方法论供他人复现；对关注 AI 选举风险治理者有参考意义。

**证据与限制：**评测分数为 Anthropic 自建基准下的自报结果，仅反映特定提示词集表现；自主影响力操作测试在受控模拟环境进行，不代表真实攻击下的效果；官方建议用户通过官方渠道核实重要选举信息。

[原文](https://www.anthropic.com/news/election-safeguards-update)
