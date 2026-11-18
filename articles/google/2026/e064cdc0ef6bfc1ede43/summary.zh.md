---
article_id: e064cdc0ef6bfc1ede43
source_content_hash: 39d493c1a7f0943e7e656ada1fd0aadf0a48e69c1343582a7ae5d63adb02604e
generated_at: '2026-11-18T03:09:37+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 39d493c1a7f0943e7e65
source_anchor: bad actors are now using autonomous LLM frameworks to continuously
  scan software updates
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-18T03:09:37+00:00'
  source_content_hash: 39d493c1a7f0943e7e656ada1fd0aadf0a48e69c1343582a7ae5d63adb02604e
  reading_scope: full_text
---

# 以Google AI Threat Defense应对自动化网络威胁

博客援引当时最新AI Threat Tracker报告称，攻击者已使用自主LLM框架持续扫描软件更新、识别已修补漏洞并构建攻击，全程无需人工参与。为应对机器速度的威胁，博客介绍Google AI Threat Defense，将Gemini等前沿模型、Wiz的上下文与优先级判断、CodeMender自动修补和Mandiant专业经验结合，以持续发现并修复缺陷。

**阅读价值：**可用于理解自动化漏洞利用带来的防御时效压力，以及将威胁情报、上下文排序和自动修补组合的防御思路。

**证据与限制：**文章是官方方案简介，未给出攻击活动的样本、检测率、修补成功率或独立验证，不能据此确认实际防御效果或所有攻击均已完全自主化。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/gtig-ai-threat-tracker-q4-2026)
