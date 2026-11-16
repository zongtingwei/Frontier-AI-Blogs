---
article_id: 6719220a430a909cbc54
source_content_hash: c06410edd460a27c3c94d3a5198ec82bc26f7f125d8487ff2477f757d892501a
generated_at: '2026-11-16T06:31:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c06410edd460a27c3c94
source_anchor: They consist of 300 harmful requests (such as attempts to have Claude
  generate election misinformation) paired with 300 legitimate requests
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:31:50+00:00'
  source_content_hash: c06410edd460a27c3c94d3a5198ec82bc26f7f125d8487ff2477f757d892501a
  reading_scope: full_text
---

# Anthropic 美国中期选举前更新 Claude 选举安全防护措施

博客介绍 Anthropic 针对选举场景的安全防护：通过 character training 与 system prompt 强化政治中立，并用评估衡量模型的公正性。官方报告 Opus 4.7 与 Sonnet 4.6 在政治平衡评估中分别得 95% 和 96%，在含 300 条有害与 300 条合法请求的 600 条选举测试提示中恰当响应率达 100% 和 99.8%。此外介绍使用政策执行、分类器与威胁情报团队、指向 TurboVote 的选举横幅，以及网页搜索触发评估（触发率 92% 和 95%）。

**阅读价值：**了解 AI 公司如何系统性评测和缓解选举相关滥用风险，包括政治偏见评估方法、影响操作模拟测试和开源数据集，可借鉴用于模型安全评估设计。

**证据与限制：**各项指标均为 Anthropic 自报的评估结果，依赖其自建测试提示和分类器；自主影响操作测试表明在无防护时部分模型仍能完成过半任务，防护有效性以官方测试为准，不代表真实环境中对所有滥用情形的覆盖。

[原文](https://www.anthropic.com/news/election-safeguards-update)
