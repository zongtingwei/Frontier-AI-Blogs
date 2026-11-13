---
article_id: 24bc39ed487b311108ae
source_content_hash: e596bb3f807219327c92c4cf09ddfaea424823786fadb6fcaa173fc611bde7e4
generated_at: '2026-11-13T06:37:39+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 5deb9838e97f19
source_anchor: We developed mitigations for these three major classes of safety risks
validation: schema, Chinese text, exact source anchor, source version
---

# Operator 系统卡

系统卡介绍 Operator 研究预览版的计算机操作能力，以及围绕有害任务、操作错误和提示注入开展的红队测试与分层防护。官方报告其说服风险为中等，其他三项前沿风险为低；在指定测试中，缓解后模型的提示注入易感率为 23%，关键动作确认召回率为 92%。后续 API 补充说明强调隔离执行和开发者监督，并指出非浏览器环境可靠性仍有限。

**阅读价值：**为计算机操作智能体的风险建模提供参考，可借鉴任务与动作分级、关键步骤确认、监督模式和独立注入监测。

**证据与限制：**评级和比例来自特定内部评测及受约束红队测试，不代表真实环境中的安全保证；生物风险工具评测不是湿实验验证，未知攻击和操作错误仍可能发生。

[原文](https://openai.com/index/operator-system-card)
