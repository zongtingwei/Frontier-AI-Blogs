---
article_id: 099a71668d91e44ce7ce
source_content_hash: 789c1affdac0440970c4adcad071c4f4965a82c2afcbc4912964e278eaf6e323
generated_at: '2026-11-13T06:46:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 80f3539cbaa39c
source_anchor: These behaviors gave us unique insights into this adversary’s operations,
  including into infrastructure and capabilities
validation: schema, Chinese text, exact source anchor, source version
---

# STORM-0817：与伊朗有关联的恶意软件及数据抓取活动

OpenAI 报告封禁了一组据可信来源评估归属于 STORM-0817 的伊朗威胁行为者账户，其利用模型调试 Android 恶意软件及控制端代码、开发 Instagram 抓取工具，并将潜在目标的 LinkedIn 档案译成波斯语。提示中的代码暴露了仍在开发的监控能力和测试基础设施，相关指标已与行业伙伴共享。官方判断模型带来的恶意网络能力提升有限且属增量性质。

**阅读价值：**帮助防御团队理解模型如何被用于恶意开发和侦察，并可结合文中域名、应用包名及服务端路径开展历史威胁排查。

**证据与限制：**归属判断依赖外部可信来源；能力描述主要来自账户交互及代码片段，部分工具尚未完全运行，不能据此认定所有数据窃取能力均已成功部署。

[原文](https://openai.com/index/disrupting-malicious-uses-of-ai-storm-0817)
