---
article_id: ad577cc4d385593cb7c0
source_content_hash: 2bc39c30809a5848ff3241dcad3fff7f317025c5df08e40069b69cf931cb8e18
generated_at: '2026-11-16T06:30:08+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 2bc39c30809a5848ff32
source_anchor: They found that Claude reliably refused a single harmful request, but
  could miss a malicious campaign
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:30:08+00:00'
  source_content_hash: 2bc39c30809a5848ff3241dcad3fff7f317025c5df08e40069b69cf931cb8e18
  reading_scope: full_text
---

# Anthropic 介绍2026年美国中期选举的信息服务与安全防护

博客介绍 Anthropic 为美国中期选举加强 Claude 防护：分析一周内约25万段美国用户对话，发现政治相关内容占5.75%，选举或投票内容占0.51%。当时计划将 Democracy Works 汇集的官方投票信息及选举结果直接纳入回答，并通过政治偏见评测和外部审查改进回答平衡性。外部测试发现，Claude 能拒绝单次有害请求，却可能漏判拆分成多个任务的恶意活动；官方据此新增分类器，并报告封禁了涉及虚假新闻的账号。

**阅读价值：**可用于设计选举问答的信息来源机制与安全评测：结合左右立场配对提示、跨请求的多步骤滥用测试，以及分类器告警后的人工复核，检查回答偏向和防护遗漏。

**证据与限制：**使用比例来自2026年9月21日至27日美国 Claude.ai 消费者对话抽样及模型分类，不能代表所有地区、平台或整个选举周期。官方报告的99%政治平衡性得分仅对应特定评测；外部审查仍发现多余反驳及立场间措辞不均，新增防护也未提供量化效果或实际选举影响证据。

[原文](https://www.anthropic.com/news/2026-us-midterms)
