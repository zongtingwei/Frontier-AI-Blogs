---
article_id: 3dec299964e674ad1760
source_content_hash: f793990cb28bb9f37d905315163e25043b12021c08e798ece58eff963309e86e
generated_at: '2026-11-13T07:03:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ff59009b57d5b3
source_anchor: It also requires designing the system so that the impact of manipulation
  is constrained
validation: schema, Chinese text, exact source anchor, source version
---

# 设计能够抵御提示注入的 AI 智能体

文章将现实提示注入视为类似社会工程的操纵：攻击者借外部内容诱导智能体执行用户未要求的行为，因此防御既要识别攻击，也要限制受骗后的影响。官方介绍结合安全训练、来源与危险动作分析，以及 Safe Url 对潜在敏感信息外传的确认或拦截机制。文中还说明沙箱与通信检查的作用，并建议按照同类人类岗位应有的权限约束设计智能体系统。

**阅读价值：**为浏览、邮件和工具调用智能体提供架构参考：明确不可信输入与危险操作的连接，在信息外传和高影响动作处设置独立控制。

**证据与限制：**文章没有给出整体防御成功率；邮件案例的50%成功率对应特定历史攻击和提示，不能代表一般风险水平。作者也未声称输入过滤或 Safe Url 能彻底消除提示注入。

[原文](https://openai.com/index/designing-agents-to-resist-prompt-injection)
